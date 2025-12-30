pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Env Check') {
            steps {
                sh '''
                echo "=== ENV CHECK ==="
                pwd
                ls -al
                echo "JMETER_BIN=$JMETER_BIN"
                '''
            }
        }

        stage('Run JMeter Script') {
            steps {
                sh '''
                echo "=== RUN JMETER ==="
                chmod +x performance/scripts/run_jmeter.sh

                # 실행 (suffix는 jenkins 표시용)
                bash performance/scripts/run_jmeter.sh network_interface_list _jenkins
                '''
            }
        }
    }

    post {
        always {
            echo "=== ARCHIVE JTL ==="
            archiveArtifacts artifacts: 'performance/result/*.jtl', fingerprint: true
        }

        failure {
            echo "❌ JMeter execution failed"
        }

        success {
            echo "✅ JMeter execution succeeded"
        }
    }
}
