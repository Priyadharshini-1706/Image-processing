from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, send_file, current_app
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from models import db, User, Image, ImagePermission, AccessRequest
from cloud_storage import CloudStorageService
from email_service import EmailService
from utils import validate_image_file, format_file_size, admin_required, get_file_size
from datetime import datetime
import os

main = Blueprint('main', __name__)

@main.route('/')
def index():
    """Home page - redirect to dashboard if logged in, else login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return redirect(url_for('main.login'))

@main.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            flash('Please provide both email and password', 'error')
            return render_template('login.html')
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password) and user.is_active:
            login_user(user, remember=True)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('login.html')

@main.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('main.login'))

@main.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    # Get user's uploaded images
    uploaded_images = Image.query.filter_by(uploader_id=current_user.id).order_by(Image.created_at.desc()).limit(10).all()
    
    # Get images user has access to
    user_permissions = ImagePermission.query.filter_by(user_id=current_user.id).all()
    accessible_image_ids = [perm.image_id for perm in user_permissions]
    accessible_images = Image.query.filter(Image.id.in_(accessible_image_ids)).order_by(Image.created_at.desc()).limit(10).all() if accessible_image_ids else []
    
    # Get pending access requests
    pending_requests = AccessRequest.query.filter_by(requester_id=current_user.id, status='pending').order_by(AccessRequest.created_at.desc()).all()
    
    # Admin: Get all pending requests
    admin_pending_requests = []
    if current_user.is_admin():
        admin_pending_requests = AccessRequest.query.filter_by(status='pending').order_by(AccessRequest.created_at.desc()).limit(10).all()
    
    return render_template('dashboard.html',
                         uploaded_images=uploaded_images,
                         accessible_images=accessible_images,
                         pending_requests=pending_requests,
                         admin_pending_requests=admin_pending_requests)

@main.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    """Upload image"""
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        description = request.form.get('description', '')
        is_public = request.form.get('is_public') == 'on'
        
        # Validate file
        is_valid, error_message = validate_image_file(file)
        if not is_valid:
            flash(error_message, 'error')
            return redirect(request.url)
        
        # Upload to cloud storage
        cloud_storage = CloudStorageService()
        cloud_storage.init_app(current_app)
        
        upload_result = cloud_storage.upload_file(file)
        if not upload_result:
            flash('Failed to upload image to cloud storage', 'error')
            return redirect(request.url)
        
        # Save to database
        file_size = get_file_size(file)
        
        image = Image(
            filename=upload_result['filename'],
            original_filename=file.filename,
            cloud_url=upload_result['url'],
            file_size=file_size,
            mime_type=file.content_type,
            uploader_id=current_user.id,
            description=description,
            is_public=is_public
        )
        
        db.session.add(image)
        db.session.commit()
        
        # Send notification
        try:
            EmailService.send_image_uploaded_notification(image, current_user)
        except Exception as e:
            print(f"Error sending email notification: {str(e)}")
        
        flash('Image uploaded successfully!', 'success')
        return redirect(url_for('main.images'))
    
    return render_template('upload.html')

@main.route('/images')
@login_required
def images():
    """View all accessible images"""
    page = request.args.get('page', 1, type=int)
    
    # Get images user can access
    if current_user.is_admin():
        # Admin can see all images
        images_query = Image.query
    else:
        # Regular users see public images and images they have permission for
        user_permissions = ImagePermission.query.filter_by(user_id=current_user.id).all()
        accessible_image_ids = [perm.image_id for perm in user_permissions]
        images_query = Image.query.filter(
            db.or_(
                Image.is_public == True,
                Image.id.in_(accessible_image_ids) if accessible_image_ids else False,
                Image.uploader_id == current_user.id
            )
        )
    
    images = images_query.order_by(Image.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    
    return render_template('images.html', images=images)

@main.route('/image/<int:image_id>')
@login_required
def view_image(image_id):
    """View a specific image"""
    image = Image.query.get_or_404(image_id)
    
    # Check access
    has_access = (
        image.is_public or
        image.uploader_id == current_user.id or
        current_user.is_admin() or
        ImagePermission.query.filter_by(image_id=image_id, user_id=current_user.id).first() is not None
    )
    
    if not has_access:
        flash('You do not have access to this image', 'error')
        return redirect(url_for('main.images'))
    
    # Get presigned URL for viewing
    cloud_storage = CloudStorageService()
    cloud_storage.init_app(current_app)
    
    s3_key = f"images/{image.filename}"
    image_url = cloud_storage.get_presigned_url(s3_key, expiration=3600)
    
    if not image_url:
        image_url = image.cloud_url
    
    return render_template('view_image.html', image=image, image_url=image_url, has_permission=has_access)

@main.route('/request_access/<int:image_id>', methods=['POST'])
@login_required
def request_access(image_id):
    """Request access to an image"""
    image = Image.query.get_or_404(image_id)
    
    # Check if already has access
    has_access = (
        image.is_public or
        image.uploader_id == current_user.id or
        ImagePermission.query.filter_by(image_id=image_id, user_id=current_user.id).first() is not None
    )
    
    if has_access:
        flash('You already have access to this image', 'info')
        return redirect(url_for('main.view_image', image_id=image_id))
    
    # Check if request already exists
    existing_request = AccessRequest.query.filter_by(
        image_id=image_id,
        requester_id=current_user.id,
        status='pending'
    ).first()
    
    if existing_request:
        flash('You already have a pending request for this image', 'info')
        return redirect(url_for('main.view_image', image_id=image_id))
    
    message = request.form.get('message', '')
    
    access_request = AccessRequest(
        image_id=image_id,
        requester_id=current_user.id,
        message=message,
        status='pending'
    )
    
    db.session.add(access_request)
    db.session.commit()
    
    # Send notification to admins
    try:
        admin_users = User.query.filter_by(role='admin', is_active=True).all()
        admin_emails = [admin.email for admin in admin_users]
        if admin_emails:
            EmailService.send_access_request_notification(access_request, image, current_user, admin_emails)
    except Exception as e:
        print(f"Error sending email notification: {str(e)}")
    
    flash('Access request submitted successfully', 'success')
    return redirect(url_for('main.view_image', image_id=image_id))

@main.route('/access_requests')
@login_required
def access_requests():
    """View access requests"""
    if current_user.is_admin():
        # Admin sees all requests
        page = request.args.get('page', 1, type=int)
        requests = AccessRequest.query.order_by(AccessRequest.created_at.desc()).paginate(
            page=page, per_page=20, error_out=False
        )
    else:
        # Regular users see only their requests
        page = request.args.get('page', 1, type=int)
        requests = AccessRequest.query.filter_by(requester_id=current_user.id).order_by(
            AccessRequest.created_at.desc()
        ).paginate(page=page, per_page=20, error_out=False)
    
    return render_template('access_requests.html', requests=requests)

@main.route('/approve_request/<int:request_id>', methods=['POST'])
@login_required
@admin_required
def approve_request(request_id):
    """Approve an access request"""
    access_request = AccessRequest.query.get_or_404(request_id)
    
    if access_request.status != 'pending':
        flash('This request has already been processed', 'error')
        return redirect(url_for('main.access_requests'))
    
    # Create permission
    permission = ImagePermission(
        image_id=access_request.image_id,
        user_id=access_request.requester_id,
        permission_type='view',
        granted_by=current_user.id
    )
    
    db.session.add(permission)
    
    # Update request
    access_request.status = 'approved'
    access_request.reviewed_by = current_user.id
    access_request.reviewed_at = datetime.utcnow()
    
    db.session.commit()
    
    # Send notification
    try:
        image = Image.query.get(access_request.image_id)
        requester = User.query.get(access_request.requester_id)
        EmailService.send_access_approved_notification(access_request, image, requester)
    except Exception as e:
        print(f"Error sending email notification: {str(e)}")
    
    flash('Access request approved', 'success')
    return redirect(url_for('main.access_requests'))

@main.route('/reject_request/<int:request_id>', methods=['POST'])
@login_required
@admin_required
def reject_request(request_id):
    """Reject an access request"""
    access_request = AccessRequest.query.get_or_404(request_id)
    
    if access_request.status != 'pending':
        flash('This request has already been processed', 'error')
        return redirect(url_for('main.access_requests'))
    
    # Update request
    access_request.status = 'rejected'
    access_request.reviewed_by = current_user.id
    access_request.reviewed_at = datetime.utcnow()
    
    db.session.commit()
    
    # Send notification
    try:
        image = Image.query.get(access_request.image_id)
        requester = User.query.get(access_request.requester_id)
        EmailService.send_access_rejected_notification(access_request, image, requester)
    except Exception as e:
        print(f"Error sending email notification: {str(e)}")
    
    flash('Access request rejected', 'info')
    return redirect(url_for('main.access_requests'))

@main.route('/delete_image/<int:image_id>', methods=['POST'])
@login_required
def delete_image(image_id):
    """Delete an image"""
    image = Image.query.get_or_404(image_id)
    
    # Check permission
    if not (current_user.is_admin() or image.uploader_id == current_user.id):
        flash('You do not have permission to delete this image', 'error')
        return redirect(url_for('main.images'))
    
    # Delete from cloud storage
    cloud_storage = CloudStorageService()
    cloud_storage.init_app(current_app)
    s3_key = f"images/{image.filename}"
    cloud_storage.delete_file(s3_key)
    
    # Delete from database
    db.session.delete(image)
    db.session.commit()
    
    flash('Image deleted successfully', 'success')
    return redirect(url_for('main.images'))

