resource "yandex_mdb_postgresql_cluster" "lab_postgresql" {
  name        = "lab-postgresql"
  folder_id   = var.yc_folder
  environment = "PRODUCTION"
  network_id  = var.vpc_network_id

  config {
    version = 15
    resources {
      resource_preset_id = "c3-c2-m4"
      disk_type_id       = "network-ssd"
      disk_size          = 20
    }
    # pooler_config { pooling_mode = "SESSION" } # опционально
  }

  host {
    zone             = "kz1-a"
    subnet_id        = var.vpc_subnet_id
    assign_public_ip = false
  }
}

# Пользователь отдельно
resource "yandex_mdb_postgresql_user" "lab_user" {
  cluster_id = yandex_mdb_postgresql_cluster.lab_postgresql.id
  name       = "user"
  password   = "password" # замени на секрет, не коммить в git
}

# База отдельно
resource "yandex_mdb_postgresql_database" "lab_db" {
  cluster_id = yandex_mdb_postgresql_cluster.lab_postgresql.id
  name       = "db"
  owner      = yandex_mdb_postgresql_user.lab_user.name
}

# Локальные переменные без звездочных плясок
locals {
  dbuser     = yandex_mdb_postgresql_user.lab_user.name
  dbpassword = yandex_mdb_postgresql_user.lab_user.password
  dbhosts    = [for h in yandex_mdb_postgresql_cluster.lab_postgresql.host : h.fqdn]
  dbhost     = local.dbhosts[0]
  # если не используешь пулер — 5432
  dburi      = "postgresql://${local.dbuser}:${local.dbpassword}@${local.dbhost}:5432/${yandex_mdb_postgresql_database.lab_db.name}"
}
