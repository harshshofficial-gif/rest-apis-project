BLOCKLIST = set()
#blocklist is a set that will be used to store the unique identifiers (jti) of JWT tokens that have been revoked. When a user logs out, their token's jti will be added to this blocklist, and any subsequent requests with that token will be denied access. This is a common approach to handle token revocation in applications that use JWT for authentication.
#BLOCKLIST = set()
