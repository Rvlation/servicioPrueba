pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    stages {
        stage('Descargar código') {
            steps {
                checkout scm
            }
        }

        stage('Construir imagen Docker') {
            steps {
                sh 'docker build -t "servicio-python:ci-${BUILD_NUMBER}" .'
            }
        }

        stage('Ejecutar pruebas') {
            steps {
                sh 'docker run --rm -i "servicio-python:ci-${BUILD_NUMBER}" python - < test_app.py'
            }
        }
    }
}
