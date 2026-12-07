pid_file = "/tmp/pidfile"

vault {
    address = "http://vault:8200"
}

auto_auth {
    method "approle" {
        mount_path = "auth/approle"
        config = {
            role_id_file_path = "/vault/config/role_id"
            secret_id_file_path = "/vault/config/secret_id"
            remove_secret_id_file_after_reading = false
        }
    }
}

template {
    source="/vault/config/admin_password.tpl"
    destination="/vault/secrets/admin_password"
    perms=640
}