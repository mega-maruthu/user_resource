from .models import UserProfile

def validate_user_payload(data, current_user_id=None):
    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    mobile = data.get('mobile', '').strip()
    status = data.get('status', 'active').strip()

    if not username or not email or not mobile:
        return "Username, email, and mobile are strictly required fields."

    if "@" not in email:
        return "Invalid format: Email must contain an '@' symbol."

    if len(mobile) != 10 or not mobile.isdigit():
        return "Invalid format: Mobile number must consist of exactly 10 numeric digits."

    existing_user = UserProfile.objects.filter(username=username).first()
    if existing_user and existing_user.id != current_user_id:
        return "Database conflict: This username is already registered."

    return None