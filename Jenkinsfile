pipeline {
    agent any

    environment {
        IMAGE_NAME = 'appsegura'
    }

    stages {
        stage('Build') {
            steps {
                echo '=== ETAPA BUILD: compilacion y construccion de imagen ==='
                sh 'python3 -m py_compile main.py test_main.py'
                sh 'docker build -t appsegura .'
            }
        }

        stage('Test') {
            steps {
                echo '=== ETAPA TEST: pruebas unitarias ==='
                sh 'python3 -m pip install -q --user --break-system-packages -r requirements.txt || true'
                sh 'python3 -m pytest -q test_main.py'
            }
        }

        stage('Analyze') {
            steps {
                echo '=== ETAPA ANALYZE: documentacion con Doxygen ==='
                sh 'doxygen Doxyfile'
                sh 'test -f docs/html/index.html && echo "Documentacion generada correctamente"'
            }
        }

        stage('Deploy') {
            steps {
                echo '=== ETAPA DEPLOY: contenedor appsegura en el puerto 5000 ==='
                sh 'docker rm -f appsegura || true'
                sh 'docker run -d --name appsegura --network monitor_monitoring -p 5000:5000 appsegura'
                sh 'sleep 5 && docker ps --filter name=appsegura --format "{{.Names}} {{.Status}}"'
                sh 'test "$(docker inspect -f "{{.State.Running}}" appsegura)" = "true" && echo CONTENEDOR_ACTIVO'
            }
        }
    }

    post {
        success {
            echo 'Pipeline Formativa N3 finalizado: SUCCESS'
        }
        failure {
            echo 'Pipeline Formativa N3 finalizado: FAILURE'
        }
    }
}
