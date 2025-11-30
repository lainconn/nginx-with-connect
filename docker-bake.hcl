group "all" {
  targets = ["app", "webgate"]
}

target "app" {
    context = "docker/app"
    dockerfile = "Dockerfile"
    tags = ["ollama-client:latest"]
}

target "webgate" {
    context = "docker/nginx-with-connect"
    dockerfile = "Dockerfile"
    tags = ["nginx-with-connect:latest"]
}