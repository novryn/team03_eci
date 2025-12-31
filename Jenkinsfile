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
                      blk_sched_get_load \
                      blk_sched_get_spike \
                      blk_snap_get_load \
                      blk_snap_get_spike \
                      blk_stor_get_load \
                      blk_stor_get_spike \
                      ct_vm_get_load \
                      ct_vm_get_spike \
                      nt_nic_get_load \
                      nt_nic_get_spike \
                      nt_pip_get_load \
                      nt_pip_get_spike \
                      nt_sbnt_get_load \
                      nt_sbnt_get_spike \
                      nt_vnet_get_load \
                      nt_vnet_get_spike \
                      vm_create_delete \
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

                export REQUIRE_GET=true

                python analyze_result.py performance/result/blk_sched_get_load_jenkins.jtl
                python analyze_result.py performance/result/blk_sched_get_spike_jenkins.jtl
                python analyze_result.py performance/result/blk_snap_get_load_jenkins.jtl
                python analyze_result.py performance/result/blk_snap_get_spike_jenkins.jtl
                python analyze_result.py performance/result/blk_stor_get_load_jenkins.jtl
                python analyze_result.py performance/result/blk_stor_get_spike_jenkins.jtl
                python analyze_result.py performance/result/ct_vm_get_load_jenkins.jtl
                python analyze_result.py performance/result/ct_vm_get_spike_jenkins.jtl
                python analyze_result.py performance/result/nt_nic_get_load_jenkins.jtl
                python analyze_result.py performance/result/nt_nic_get_spike_jenkins.jtl
                python analyze_result.py performance/result/nt_pip_get_load_jenkins.jtl
                python analyze_result.py performance/result/nt_pip_get_spike_jenkins.jtl
                python analyze_result.py performance/result/nt_sbnt_get_load_jenkins.jtl
                python analyze_result.py performance/result/nt_sbnt_get_spike_jenkins.jtl
                python analyze_result.py performance/result/nt_vnet_get_load_jenkins.jtl
                python analyze_result.py performance/result/nt_vnet_get_spike_jenkins.jtl

                export REQUIRE_GET=false
                python analyze_result.py performance/result/vm_create_delete_jenkins.jtl

                export REQUIRE_GET=true
                python analyze_result.py performance/result/object_buckets_jenkins.jtl
                python analyze_result.py performance/result/object_user_grants_jenkins.jtl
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