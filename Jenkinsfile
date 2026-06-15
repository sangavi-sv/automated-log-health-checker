pipeline {

    agent any

    stages {

        stage('Build and Run via Ansible') {

            steps {

                sh '''
                ansible-playbook \
                -i ansible/inventory.ini \
                ansible/deploy.yml
                '''
            }
        }

        stage('Archive Reports') {

            steps {

                archiveArtifacts artifacts: 'reports/*.html'
            }
        }
    }

    post {

        success {
            echo 'Log analysis completed successfully.'
        }

        failure {
            echo 'Log analysis failed.'
        }
    }
}
