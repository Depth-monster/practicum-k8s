output "cluster_id" {
  value = yandex_mdb_postgresql_cluster.lab_postgresql.id
}

output "database_uri" {
  value = local.dburi
  sensitive = true
}

output "database_hosts" {
  value = join(",", local.dbhosts)
}
