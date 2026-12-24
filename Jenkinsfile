pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        timeout(time: 15, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    environment {
        APP_IP     = '74.225.190.142'
        APP_SERVER = "azureuser@${APP_IP}"
        IMAGE      = 'cicd-demo-app'
        TAG        = "${BUILD_NUMBER}"
    }

    stages {
        stage('Install and Lint') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --default-timeout=30 -r requirements.txt pytest flake8
                    flake8 app.py test_app.py
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $IMAGE:$TAG .'
            }
        }

        stage('Deploy') {
            steps {
                sshagent(['app-server-key']) {
                    sh '''
                        docker save $IMAGE:$TAG | ssh -o StrictHostKeyChecking=no $APP_SERVER docker load
                        ssh -o StrictHostKeyChecking=no $APP_SERVER "docker rm -f my-app || true; docker run -d --name my-app -p 80:5000 --restart unless-stopped $IMAGE:$TAG"
                    '''
                }
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    for i in 1 2 3 4 5 6 7 8 9 10; do
                        if curl -fs http://$APP_IP/health; then
                            echo
                            exit 0
                        fi
                        echo "waiting for app... ($i)"
                        sleep 3
                    done
                    exit 1
                '''
            }
        }
    }
}
