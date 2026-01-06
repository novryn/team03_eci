pipeline {
    agent any

    stages {

        stage('Clean Workspace (Before)') {
            steps {
                cleanWs()
            }
        }

        stage('Checkout') {
            steps {
                checkout scm
            }
        }



        stage('Run API Functional Tests (Parallel)') {
            parallel {

                stage('API - BlockStorage') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/blockstorage -v \
                          --alluredir=allure-results
                        '''
                    }
                }

                stage('API - Compute') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/compute -v \
                          --alluredir=allure-results
                        '''
                    }
                }

                stage('API - Network') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/network -v \
                          --alluredir=allure-results
                        '''
                    }
                }

                stage('API - Object') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/object -v \
                          --alluredir=allure-results
                        '''
                    }
                }

                stage('API - Home') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/test_home.py -v \
                          --alluredir=allure-results
                        '''
                    }
                }

                stage('API - Infra') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/test_infra.py -v \
                          --alluredir=allure-results
                        '''
                    }
                }

                stage('API - ParallelFileSystem') {
                    steps {
                        sh '''
                        cd project_root
                        #웹콘솔에 접속 불가해서 임시로 설치 스크립트 추가
                        python3 -m ensurepip --upgrade || true
                        python3 -m pip install --user allure-pytest || true
                        .venv/bin/python -m pytest tests/api/test_parallelfilesystem.py -v \
                          --alluredir=allure-results
                        '''
                    }
                }
            }
        }

        stage('Run Performance Tests (Parallel)') {
            parallel {

                stage('LOAD (INITIAL)') {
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
                            '''
                        }
                    }
                }

                stage('SPIKE') {
                    steps {
                        withCredentials([
                            string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
                            string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
                        ]) {
                            sh '''
                            cd project_root
                            chmod +x performance/scripts/run_jmeter.sh
                            echo "=== RUN SPIKE ==="
                            bash performance/scripts/run_jmeter.sh --glob "*_spike.jmx" _jenkins
                            '''
                        }
                    }
                }

                stage('SOAK') {
                    steps {
                        withCredentials([
                            string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
                            string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
                        ]) {
                            sh '''
                            cd project_root
                            chmod +x performance/scripts/run_jmeter.sh
                            echo "=== RUN SOAK ==="
                            bash performance/scripts/run_jmeter.sh --glob "*_soak.jmx" _jenkins
                            '''
                        }
                    }
                }
            }
        }

        stage('LOAD (RECOVERY)') {
            steps {
                withCredentials([
                    string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
                    string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
                ]) {
                    sh '''
                    cd project_root
                    chmod +x performance/scripts/run_jmeter.sh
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
                shopt -s nullglob
                FILES=(performance/result/*_nonget_*.jtl)

                if [ ${#FILES[@]} -eq 0 ]; then
                  echo "[SKIP] No NON-GET test results found"
                else
                  for f in "${FILES[@]}"; do
                    python3 performance/scripts/analyze_result.py "$f" || true
                  done
                fi

                echo "=== VERIFY LOAD (GET) ==="
                export REQUIRE_GET=true
                for f in performance/result/*_load_jenkins*.jtl; do
                  [ -f "$f" ] || continue
                  python3 performance/scripts/analyze_result.py "$f" || true
                done

                echo "=== VERIFY SPIKE (GET) ==="
                for f in performance/result/*_spike_jenkins.jtl; do
                  [ -f "$f" ] || continue
                  python3 performance/scripts/analyze_spike_result.py "$f" || true
                done

                echo "=== VERIFY SOAK ==="
                for f in performance/result/*_soak_jenkins.jtl; do
                  [ -f "$f" ] || continue
                  python3 performance/scripts/analyze_soak_result.py "$f" || true
                done
                '''
            }
        }

           stage('Run E2E Tests') {
        steps {
            sh '''
            cd project_root
            echo "=== RUN E2E TESTS (SEQUENTIAL) ==="

            # 웹콘솔 제약 때문에 임시 설치 로직 유지
            python3 -m ensurepip --upgrade || true
            python3 -m pip install --user allure-pytest || true

            .venv/bin/python -m pytest tests/e2e -v \
            --alluredir=allure-results
            '''
            }
        }
    }

 
    post {
        always {
            allure(
                includeProperties: false,
                jdk: '',
                results: [[path: 'project_root/allure-results']]
            )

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
    }
}