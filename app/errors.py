# σφαλματα της λογικης, οι controllers τα μετατρεπουν σε http status
class NotFound(Exception): pass
class Conflict(Exception): pass
class Unauthorized(Exception): pass
