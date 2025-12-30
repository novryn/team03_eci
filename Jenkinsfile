pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Run Performance Test') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'ECI_ACCOUNT',
                        usernameVariable: 'ECI_USERNAME',
                        passwordVariable: 'ECI_PASSWORD'
                    )
                ]) {
                    sh '''
                    cd project_root
                    chmod +x performance/scripts/run_jmeter.sh
                    chmod +x performance/scripts/get_token.sh

                    export ECI_ACCESS_TOKEN=$(bash performance/scripts/get_token.sh)

                    bash performance/scripts/run_jmeter.sh network_interface_list _jenkins
                    '''
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'performance/result/*.jtl', fingerprint: true
            archiveArtifacts artifacts: 'performance/report/**', fingerprint: true
        }

        failure {
            echo "❌ Performance test failed"
        }

        success {
            echo "✅ Performance test succeeded"
        }
    }
}
