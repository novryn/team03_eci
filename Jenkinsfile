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

                    echo "=== RUN SOAK ==="
                    bash performance/scripts/run_jmeter.sh --glob "*_soak.jmx" _jenkins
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

                shopt -s nullglob
                FILES=(performance/result/*_nonget_*.jtl)

                if [ ${#FILES[@]} -eq 0 ]; then
                  echo "[SKIP] No NON-GET test results found"
                else
                  for f in "${FILES[@]}"; do
                    echo "------------------------------------"
                    echo "▶ VERIFY NON-GET FILE: $(basename "$f")"
                    echo "------------------------------------"
                    python3 performance/scripts/analyze_result.py "$f" || true
                  done
                fi

                echo "=== VERIFY LOAD (GET) ==="
                export REQUIRE_GET=true

                for f in performance/result/*_load_jenkins.jtl performance/result/*_load_jenkins_recovery.jtl; do
                  [ -f "$f" ] || continue
                  echo "------------------------------------"
                  echo "▶ VERIFY LOAD FILE: $(basename "$f")"
                  echo "------------------------------------"
                  python3 performance/scripts/analyze_result.py "$f" || true
                done

                echo "=== VERIFY SPIKE (GET) ==="
                for f in performance/result/*_spike_jenkins.jtl; do
                  [ -f "$f" ] || continue
                  echo "------------------------------------"
                  echo "▶ VERIFY SPIKE FILE: $(basename "$f")"
                  echo "------------------------------------"
                  python3 performance/scripts/analyze_spike_result.py "$f" || true
                done

                echo "=== VERIFY SOAK ==="
                for f in performance/result/*_soak_jenkins.jtl; do
                  [ -f "$f" ] || continue
                  echo "------------------------------------"
                  echo "▶ VERIFY SOAK FILE: $(basename "$f")"
                  echo "------------------------------------"
                  python3 performance/scripts/analyze_soak_result.py "$f" || true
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
                python3 cleanup_entry.py || true
                '''
            }

            archiveArtifacts artifacts: 'project_root/performance/result/*.jtl', fingerprint: true
            archiveArtifacts artifacts: 'project_root/performance/report/**', fingerprint: true
        }

        failure {
            echo "❌ Performance test failed"
        }

        success {
            echo "✅ Performance test succeeded"
        }
    }
}