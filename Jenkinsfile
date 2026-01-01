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

                    echo "=== RUN LOAD (INITIAL) ==="
                    bash performance/scripts/run_jmeter.sh --glob "*_load.jmx" _jenkins

                    echo "=== RUN SPIKE ==="
                    bash performance/scripts/run_jmeter.sh --glob "*_spike.jmx" _jenkins

                    echo "=== RUN LOAD (RECOVERY) ==="
                    bash performance/scripts/run_jmeter.sh --glob "*_load.jmx" _jenkins_recovery
                    '''
                }
            }
        }

        stage('Verify Performance Results') {
            steps {
                sh '''
                cd project_root

                echo "=== VERIFY NON-GET (ETC) ==="
                export REQUIRE_GET=false

                for f in performance/result/vm_create_delete*_jenkins*.jtl; do
                [ -f "$f" ] || continue
                python performance/scripts/analyze_result.py "$f" || true
                done
                echo "=== VERIFY LOAD (GET) ==="
                export REQUIRE_GET=true
                for f in performance/result/*_load_jenkins.jtl; do
                  python performance/scripts/analyze_result.py "$f"
                done

                for f in performance/result/*_load_jenkins_recovery.jtl; do
                  python performance/scripts/analyze_result.py "$f"
                done

                echo "=== VERIFY SPIKE (GET) ==="
                export REQUIRE_GET=true
                for f in performance/result/*_spike_jenkins.jtl; do
                  python performance/scripts/analyze_spike_result.py "$f"
                done
                '''
            }
        }
    }

    post {
        always {
            withCredentials([
                string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN')
            ]) {
                sh '''
                cd project_root
                echo "=== RUN CLEANUP (BUILD_ID=$BUILD_ID) ==="
                python cleanup_entry.py || true
                '''
            }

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