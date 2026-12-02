## How to config simple authentication

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`, then config users, their passwords and roles in `.streamlit/secrets.toml`.

Use a unique, strong password for every user. `.streamlit/secrets.toml` is git-ignored and must not be committed.

Roles can be `user`, `admin` or `super-admin`.
