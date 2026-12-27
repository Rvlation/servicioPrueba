terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "4.7.0"
    }
  }
}

provider "docker" {
  host = "unix:///var/run/docker.sock"
}

data "docker_image" "servicio" {
  name = "servicio-python:ci-1"
}

resource "docker_container" "servicio" {
  name  = "servicio-python-terraform"
  image = data.docker_image.servicio.id

  ports {
    internal = 5000
    external = 5002
    ip       = "127.0.0.1"
  }
}
