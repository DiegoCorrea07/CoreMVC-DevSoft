import jwt
from functools import wraps
from backend.utils.permissions import ROLES_PERMISOS

def authenticated_user(method):
    @wraps(method)
    async def wrapper(self, *args, **kwargs):

        auth_header = self.request.headers.get("Authorization")
        if not auth_header:
            self.set_status(401)
            self.write({"message": "Token no proporcionado"})
            return

        try:
            token_type, token = auth_header.split(" ")
            decoded = jwt.decode(token, options={"verify_signature": False})

            # Realm roles
            realm_roles = decoded.get("realm_access", {}).get("roles", [])

            # Client roles
            '''
            client_roles = []
            resource_access = decoded.get("resource_access", {})

            for client, data in resource_access.items():
                client_roles += data.get("roles", [])
            '''

            # Roles
            roles = list(set(realm_roles))

            # print("ROLES DETECTADOS POR BACKEND:", roles)

            self.current_user = {
                "username": decoded.get("preferred_username"),
                "roles": roles,
            }

            return await method(self, *args, **kwargs)

        except Exception as e:
            print("AUTH ERROR:", e)
            self.set_status(401)
            self.write({"message": "Token inválido"})
    return wrapper


def require_permission(permission_name):
    def decorator(method):
        @wraps(method)
        async def wrapper(self, *args, **kwargs):
            user = getattr(self, "current_user", None)
            if not user:
                self.set_status(401)
                self.write({"message": "Usuario no autenticado"})
                return

            # Roles del token
            user_roles = user.get("roles", [])

            # Convertimos roles a permisos usando ROLES_PERMISOS
            permisos_totales = []
            for rol in user_roles:
                if rol in ROLES_PERMISOS:
                    permisos_totales += ROLES_PERMISOS[rol]

            # Verificar si el permiso requerido está en los permisos totales
            if permission_name not in permisos_totales:
                self.set_status(403)
                self.write({"message": f"Acceso denegado. Se requiere '{permission_name}'"})
                return

            return await method(self, *args, **kwargs)
        return wrapper
    return decorator
