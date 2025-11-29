from pyramid.view import view_config
from pyramid_db.models import User

class UserView:
    def __init__(self, request):
        self.request = request

    @view_config(route_name='get_users', renderer='json')
    def get_users(self):
        users = self.request.dbsession.query(User).all()

        data = []
        for user in users:
            data.append({
                "users_id": user.users_id,
                "users_username": user.users_username,
                "users_email": user.users_email,
                "users_full_name": user.users_full_name
            })
        return {"users": data}