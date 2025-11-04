terraform {
  required_providers {
    yandex = {
      source  = "yandex-cloud/yandex"
      version = "~> 0.13"
    }
  }
}

provider "yandex" {
  cloud_id  = "ao7hbb78hdjgj0qm81ci"
  folder_id = "ao7h5qunnrh2j92ukf9c"
  endpoint  = "api.yandexcloud.kz:443"
  zone      = "kz1-a"
  token     = "zdraste"
}


#provider "yandex" {
#  service_account_key_file = file("/home/test/authorized_key.json")
#  cloud_id  = var.yc_cloud_id
#  folder_id = var.yc_folder
#  zone      = "kz1-a"
#  endpoint  = "api.yandexcloud.kz:443"
#  token     = "privet"
  # Токен подтянется из метаданных текущей ВМ, если есть сервис-аккаунт

#}
