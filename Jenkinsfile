pipeline {
    agent any

    environment {
        APP_IP     = 'YOUR_APP_SERVER_IP'
        APP_SERVER = "ubuntu@${APP_IP}"
        IMAGE      = 'cicd-demo-app'
    }

    stages {
        stage('Install and Lint') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt pytest flake8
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
                sh 'docker build -t $IMAGE:latest .'
            }
        }

        stage('Deploy') {
            steps {
                sshagent(['app-server-key']) {
                    sh '''
                        docker save $IMAGE:latest | ssh -o StrictHostKeyChecking=no $APP_SERVER docker load
                        ssh -o StrictHostKeyChecking=no $APP_SERVER "docker rm -f my-app || true; docker run -d --name my-app -p 80:5000 --restart unless-stopped $IMAGE:latest"
                    '''
                }
            }
        }

        stage('Verify') {
            steps {
                sh 'sleep 5 && curl -f http://$APP_IP/health'
            }
        }
    }
}