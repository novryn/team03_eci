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

        stage('Prepare Python Environment') {
            steps {
                sh '''
                bash -lc "
                cd project_root
                python3 -m venv .venv
                source .venv/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                pip install allure-pytest
                "
                '''
            }
        }

        stage('Run API Functional Tests (Parallel)') {
            parallel {

                stage('API - BlockStorage') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/blockstorage -v \
                          --alluredir=allure-results/api_blockstorage
                        "
                        '''
                    }
                }

                stage('API - Compute') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/compute -v \
                          --alluredir=allure-results/api_compute
                        "
                        '''
                    }
                }

                stage('API - Network') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/network -v \
                          --alluredir=allure-results/api_network
                        "
                        '''
                    }
                }

                stage('API - Object') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/object -v \
                          --alluredir=allure-results/api_object
                        "
                        '''
                    }
                }

                stage('API - Home') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/test_home.py -v \
                          --alluredir=allure-results/api_home
                        "
                        '''
                    }
                }

                stage('API - Infra') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/test_infra.py -v \
                          --alluredir=allure-results/api_infra
                        "
                        '''
                    }
                }

                stage('API - ParallelFileSystem') {
                    steps {
                        sh '''
                        bash -lc "
                        cd project_root
                        source .venv/bin/activate
                        pytest tests/api/test_parallelfilesystem.py -v \
                          --alluredir=allure-results/api_pfs
                        "
                        '''
                    }
                }
            }
        }

            //사이트 문제로 당분간 성능테스트 금지
        // stage('Run Performance Tests (Parallel)') {
        //     parallel {

        //         stage('LOAD (INITIAL)') {
        //             steps {
        //                 withCredentials([
        //                     string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
        //                     string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
        //                 ]) {
        //                     sh '''
        //                     cd project_root
        //                     chmod +x performance/scripts/run_jmeter.sh
        //                     bash performance/scripts/run_jmeter.sh --glob "*_load.jmx" _jenkins
        //                     '''
        //                 }
        //             }
        //         }

        //         stage('SPIKE') {
        //             steps {
        //                 withCredentials([
        //                     string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
        //                     string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
        //                 ]) {
        //                     sh '''
        //                     cd project_root
        //                     bash performance/scripts/run_jmeter.sh --glob "*_spike.jmx" _jenkins
        //                     '''
        //                 }
        //             }
        //         }

        //         stage('SOAK') {
        //             steps {
        //                 withCredentials([
        //                     string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN'),
        //                     string(credentialsId: 'JMETER_BIN', variable: 'JMETER_BIN')
        //                 ]) {
        //                     sh '''
        //                     cd project_root
        //                     bash performance/scripts/run_jmeter.sh --glob "*_soak.jmx" _jenkins
        //                     '''
        //                 }
        //             }
        //         }
        //     }
        // }

        stage('Run E2E Tests') {
            steps {
                sh '''
                bash -lc "
                cd project_root
                source .venv/bin/activate
                pytest tests/e2e -v \
                  --alluredir=allure-results/e2e
                "
                '''
            }
        }
    }

    post {
        always {
            allure(
                results: [[path: 'project_root/allure-results']]
            )

            withCredentials([
                string(credentialsId: 'ECI_ACCESS_TOKEN', variable: 'ECI_ACCESS_TOKEN')
            ]) {
                sh '''
                bash -lc "
                cd project_root
                export PYTHONPATH=$(pwd)
                source .venv/bin/activate
                python performance/cleanup/cleanup_entry.py || true
                "
                '''
            }

            archiveArtifacts artifacts: 'project_root/performance/result/*.jtl', fingerprint: true
            archiveArtifacts artifacts: 'project_root/performance/report/**', fingerprint: true
        }
    }
}
