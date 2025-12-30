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
                string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
                string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
                ]) {
                    sh '''
                    cd project_root
                    chmod +x performance/scripts/run_jmeter.sh

                    bash performance/scripts/run_jmeter.sh network_interface_list _jenkins
                    '''
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'project_root/performance/result/*.jtl', fingerprint: true
            archiveArtifacts artifacts: 'project_root/performance/report/**', fingerprint: true
        }

        failure {
            echo "❌ Performance test failed (check auth token expiration)"
        }

        success {
            echo "✅ Performance test succeeded"
        }
    }
}