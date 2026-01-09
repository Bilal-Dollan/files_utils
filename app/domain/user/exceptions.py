class UserError(Exception):
    pass


class UserNotFound(UserError):
    pass


class UserInactive(UserError):
    pass
