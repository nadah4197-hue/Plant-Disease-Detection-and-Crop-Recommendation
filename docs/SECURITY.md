# Original application review

The supplied Flask source contains a hard-coded session secret, plaintext password storage/comparison, a local SQL Server connection string, debug mode, unauthenticated inference routes and publicly stored uploaded images with a global counter.

Before public deployment:

- Set the session secret and database URI through environment variables. Rotate the previously embedded secret.
- Hash passwords with Werkzeug and migrate existing plaintext credentials using an authorized migration/reset procedure.
- Protect account-only routes with login checks and implement CSRF protection.
- Validate uploaded image types and sizes, avoid shared filenames and public storage, and handle invalid images.
- Disable debug mode and do not log personal contact details.
- Verify plan initialization, access enforcement, model label mappings, and model serialization compatibility.

No production deployment or database migration is claimed. The original application has not been uploaded as-is to this public repository.
