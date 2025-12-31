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

                    bash performance/scripts/run_jmeter.sh \
                      vm_list_load \
                      vm_create_delete \
                      nt_nic_get_load \
                      blk_get_load \
                      blk_get_spike \
                      object/buckets \
                      object/user_grants \
                      object/users \
                      _jenkins
                    '''
                }
            }
        }

        stage('Verify Performance Results') {
            steps {
                sh '''
                cd project_root

                echo "=== VERIFY: vm_list_load ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/vm_list_load_jenkins.jtl

                echo "=== VERIFY: vm_create_delete ==="
                export REQUIRE_GET=false
                python analyze_result.py performance/result/vm_create_delete_jenkins.jtl

                echo "=== VERIFY: network_interface_list_load ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/network_interface_list_load_jenkins.jtl

                echo "=== VERIFY: blk_get_load ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/blk_get_load_jenkins.jtl

                echo "=== VERIFY: blk_get_spike ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/blk_get_spike_jenkins.jtl

                echo "=== VERIFY: object/buckets ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/object_buckets_jenkins.jtl

                echo "=== VERIFY: object/user_grants ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/object_user_grants_jenkins.jtl

                echo "=== VERIFY: object/users ==="
                export REQUIRE_GET=true
                python analyze_result.py performance/result/object_users_jenkins.jtl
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