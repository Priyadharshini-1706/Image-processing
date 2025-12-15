from flask_mail import Mail, Message
from flask import current_app, url_for
from datetime import datetime

mail = Mail()

class EmailService:
    """Service for sending email notifications"""
    
    @staticmethod
    def send_access_request_notification(request, image, requester, admin_emails):
        """
        Send notification to admins about new access request
        
        Args:
            request: AccessRequest object
            image: Image object
            requester: User object (requester)
            admin_emails: List of admin email addresses
        """
        try:
            subject = f"New Access Request for Image: {image.original_filename}"
            body = f"""
A new access request has been submitted:

Requester: {requester.username} ({requester.email})
Image: {image.original_filename}
Description: {image.description or 'No description'}
Request Message: {request.message or 'No message provided'}

Please review and respond to this request at your earliest convenience.

Request ID: {request.id}
Requested at: {request.created_at.strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            html = f"""
            <html>
            <body>
                <h2>New Access Request</h2>
                <p>A new access request has been submitted:</p>
                <ul>
                    <li><strong>Requester:</strong> {requester.username} ({requester.email})</li>
                    <li><strong>Image:</strong> {image.original_filename}</li>
                    <li><strong>Description:</strong> {image.description or 'No description'}</li>
                    <li><strong>Request Message:</strong> {request.message or 'No message provided'}</li>
                </ul>
                <p>Please review and respond to this request at your earliest convenience.</p>
                <p><small>Request ID: {request.id} | Requested at: {request.created_at.strftime('%Y-%m-%d %H:%M:%S')}</small></p>
            </body>
            </html>
            """
            
            msg = Message(
                subject=subject,
                recipients=admin_emails,
                body=body,
                html=html
            )
            
            mail.send(msg)
            current_app.logger.info(f"Access request notification sent to admins for request {request.id}")
        except Exception as e:
            current_app.logger.error(f"Error sending access request notification: {str(e)}")
    
    @staticmethod
    def send_access_approved_notification(request, image, requester):
        """
        Send notification to requester when access is approved
        
        Args:
            request: AccessRequest object
            image: Image object
            requester: User object (requester)
        """
        try:
            subject = f"Access Approved: {image.original_filename}"
            body = f"""
Your access request has been approved!

Image: {image.original_filename}
Description: {image.description or 'No description'}

You can now view this image in your dashboard.

Request ID: {request.id}
Approved at: {request.reviewed_at.strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            html = f"""
            <html>
            <body>
                <h2>Access Approved</h2>
                <p>Your access request has been approved!</p>
                <ul>
                    <li><strong>Image:</strong> {image.original_filename}</li>
                    <li><strong>Description:</strong> {image.description or 'No description'}</li>
                </ul>
                <p>You can now view this image in your dashboard.</p>
                <p><small>Request ID: {request.id} | Approved at: {request.reviewed_at.strftime('%Y-%m-%d %H:%M:%S')}</small></p>
            </body>
            </html>
            """
            
            msg = Message(
                subject=subject,
                recipients=[requester.email],
                body=body,
                html=html
            )
            
            mail.send(msg)
            current_app.logger.info(f"Access approved notification sent to {requester.email}")
        except Exception as e:
            current_app.logger.error(f"Error sending access approved notification: {str(e)}")
    
    @staticmethod
    def send_access_rejected_notification(request, image, requester):
        """
        Send notification to requester when access is rejected
        
        Args:
            request: AccessRequest object
            image: Image object
            requester: User object (requester)
        """
        try:
            subject = f"Access Request Rejected: {image.original_filename}"
            body = f"""
Your access request has been rejected.

Image: {image.original_filename}
Description: {image.description or 'No description'}

If you have any questions, please contact the administrator.

Request ID: {request.id}
Rejected at: {request.reviewed_at.strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            html = f"""
            <html>
            <body>
                <h2>Access Request Rejected</h2>
                <p>Your access request has been rejected.</p>
                <ul>
                    <li><strong>Image:</strong> {image.original_filename}</li>
                    <li><strong>Description:</strong> {image.description or 'No description'}</li>
                </ul>
                <p>If you have any questions, please contact the administrator.</p>
                <p><small>Request ID: {request.id} | Rejected at: {request.reviewed_at.strftime('%Y-%m-%d %H:%M:%S')}</small></p>
            </body>
            </html>
            """
            
            msg = Message(
                subject=subject,
                recipients=[requester.email],
                body=body,
                html=html
            )
            
            mail.send(msg)
            current_app.logger.info(f"Access rejected notification sent to {requester.email}")
        except Exception as e:
            current_app.logger.error(f"Error sending access rejected notification: {str(e)}")
    
    @staticmethod
    def send_image_uploaded_notification(image, uploader):
        """
        Send notification when image is uploaded (optional)
        
        Args:
            image: Image object
            uploader: User object (uploader)
        """
        try:
            subject = f"Image Uploaded Successfully: {image.original_filename}"
            body = f"""
Your image has been uploaded successfully!

Image: {image.original_filename}
Description: {image.description or 'No description'}
File Size: {image.file_size / 1024:.2f} KB

You can manage this image in your dashboard.

Uploaded at: {image.created_at.strftime('%Y-%m-%d %H:%M:%S')}
"""
            
            html = f"""
            <html>
            <body>
                <h2>Image Uploaded Successfully</h2>
                <p>Your image has been uploaded successfully!</p>
                <ul>
                    <li><strong>Image:</strong> {image.original_filename}</li>
                    <li><strong>Description:</strong> {image.description or 'No description'}</li>
                    <li><strong>File Size:</strong> {image.file_size / 1024:.2f} KB</li>
                </ul>
                <p>You can manage this image in your dashboard.</p>
                <p><small>Uploaded at: {image.created_at.strftime('%Y-%m-%d %H:%M:%S')}</small></p>
            </body>
            </html>
            """
            
            msg = Message(
                subject=subject,
                recipients=[uploader.email],
                body=body,
                html=html
            )
            
            mail.send(msg)
            current_app.logger.info(f"Image uploaded notification sent to {uploader.email}")
        except Exception as e:
            current_app.logger.error(f"Error sending image uploaded notification: {str(e)}")

