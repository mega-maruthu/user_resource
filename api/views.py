import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import UserProfile
from .validators import validate_user_payload

def error_response(message, status_code=400):
    return JsonResponse({"status": "error", "message": message}, status=status_code)

@csrf_exempt
def user_list(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return error_response("Malformed JSON payload.", 400)

        validation_error = validate_user_payload(data)
        if validation_error:
            return error_response(validation_error, 400)

        user = UserProfile.objects.create(
            username=data.get('username').strip(),
            email=data.get('email').strip(),
            mobile=data.get('mobile').strip(),
            status=data.get('status', 'active').strip()
        )
        
        return JsonResponse({
            "status": "success",
            "message": "User profile provisioned successfully.",
            "data": {"id": user.id, "username": user.username, "email": user.email, "mobile": user.mobile, "status": user.status}
        }, status=201)

    elif request.method == 'GET':
        users = UserProfile.objects.all()
        serialized_users = [{"id": u.id, "username": u.username, "email": u.email, "mobile": u.mobile, "status": u.status} for u in users]
        return JsonResponse({"status": "success", "data": serialized_users}, safe=False)


@csrf_exempt
def user_detail(request, pk):
    try:
        user = UserProfile.objects.get(pk=pk)
    except UserProfile.DoesNotExist:
        return error_response("Requested user record resource does not exist.", 404)

    if request.method == 'PUT':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return error_response("Malformed JSON payload.", 400)

        validation_error = validate_user_payload(data, current_user_id=user.id)
        if validation_error:
            return error_response(validation_error, 400)

        user.username = data.get('username', user.username).strip()
        user.email = data.get('email', user.email).strip()
        user.mobile = data.get('mobile', user.mobile).strip()
        user.status = data.get('status', user.status).strip()
        user.save()

        return JsonResponse({"status": "success", "message": "User record updated successfully."})

    elif request.method == 'DELETE':
        user.delete()
        return JsonResponse({"status": "success", "message": "User record securely purged from system storage."})