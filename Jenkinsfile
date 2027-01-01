pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                sh '''
                    python3.11 -m venv .venv                                     
                    . .venv/bin/activate                                                
                    pip install -i https://mirrors.aliyun.com/pypi/simple/ -r requirements-dev.txt 
                '''
            }
        }
	stage('Lint') {
            steps {
                sh '''
                    . .venv/bin/activate      
                    ruff check .            
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate                             
                    mkdir -p reports                                
                    pytest -q --junitxml=reports/junit.xml          
                '''
            }
            post {
                always {
                    junit 'reports/junit.xml'                  
                }
            }
        }
    }
}
