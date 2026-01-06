## ▪ 성능 테스트 (Performance Test)

> **목표**
> 
> 
> 본 문서는 ECI 서비스 주요 인프라 API에 대해
> 
> **부하(Load) / 스파이크(Spike) / 소크(Soak) 테스트**를 수행하고,
> 
> 각 테스트 유형별 **SLA 기준 충족 여부를 코드 기반으로 검증**하기 위한 성능 테스트 가이드입니다.
> 

---

## ▪ 테스트 개요

> **왜 성능 테스트를 했나요?**
> 
- 다수 사용자가 동시에 API를 호출하는 상황에서 **시스템 안정성 검증**
- 요청 증가 시 **응답 지연 및 오류 발생 여부 확인**
- 급격한 트래픽 변화 및 장시간 실행에 대한 **시스템 회복력 검증**

---

## ▪ 디렉터리 구조

> 📂 performance 폴더 구성
> 

```
performance/
├── cleanup/# 테스트 후 리소스 정리
├──data/# 테스트 데이터
├── jmx/# JMeter 시나리오 파일
├── report/# HTML 성능 리포트
├── result/# 실행 결과 (.jtl)
├── scripts/# 실행 및 결과 분석 스크립트
└── README.md
```

---

## ▪ 테스트 범위

본 성능 테스트는 **ECI 서비스 주요 인프라 리소스의 조회(Read) API**를 대상으로 하며,

실제 사용자 트래픽 패턴을 기준으로 **부하 / 스파이크 / 내구 테스트**를 수행한다.

---

### ✅ 포함 범위

### 1️⃣ 핵심  API 테스트

> 실제 서비스 이용 시 가장 빈번하게 호출되는 API를 중심으로 성능 검증 수행
> 
- **컴퓨트**
    - 가상머신 목록 조회
    - 가상머신 생성
- **네트워크**
    - 네트워크 인터페이스 조회
    - 가상 네트워크 조회
    - 서브넷 조회
    - 공인 IP 조회
- **블록 스토리지**
    - 블록 스토리지 조회
    - 스냅샷 조회
    - 스냅샷 스케줄러 조회
- **오브젝트 스토리지**
    - 버킷 조회
    - 사용자 조회
    - 권한 조회

---

### 2️⃣ 테스트 유형별 적용 범위

- **Load Test**
    - 다수 사용자의 지속적인 동시 조회 요청 상황에서
    - TPS, 평균 응답 시간, P95, Error Rate 기준 충족 여부 검증
- **Spike Test**
    - 순간적인 트래픽 급증/감소 상황에서
    - 응답 안정성 및 변동성(STDEV) 검증
- **Soak Test**
    - 장시간 반복 요청 환경에서
    - 응답 시간 저하, Error Rate 증가 여부 검증

---

### 3️⃣ 제한적 생성 / 삭제 (Setup / Teardown)

> 성능 측정이 아닌 테스트 환경 유지를 위한 목적으로만 수행
> 
- 테스트 데이터 준비를 위한 리소스 생성 (POST)
- 테스트 종료 후 리소스 정리 (DELETE)

⚠️ 생성/삭제 API의 성능 지표는 **SLA 판정 대상에서 제외**

---

### ❌ 제외 범위

- 일반적인 **Create / Update / Delete API 성능 측정**

**제외 사유**

- 생성/삭제 API는 내부 리소스 할당, 비동기 처리 등으로 인해
    
    응답 시간 편차가 크고 환경 의존성이 높음
    
- 조회 API가 실제 사용자 트래픽을 가장 잘 대표하며,
    
    성능 병목 분석 목적에 더 적합하다고 판단하여 제외
    

---

### 📌 테스트 범위 참고 사항

- 본 성능 테스트는 **기능 검증이 아닌 시스템 성능 및 안정성 검증**을 목적으로 한다.
- API 기능 정상 동작 여부는 별도의 기능 테스트 결과를 전제로 한다.

---

## ▪테스트 케이스 설계

> 아래 사진은 성능 테스트의 테스트 시나리오 입니다.                                                                                        **📎 [전체 성능 테스트 케이스](https://docs.google.com/spreadsheets/d/1e8LNYk1bJ4Kj9FAFixmPWQUegHEZanXB-SdNI_wVGUc/edit?gid=1360156691#gid=1360156691)** 에서 더 자세히 확인할 수 있습니다.
> 

![image.png](attachment:bd6b6ee7-0a25-43f1-9437-0d14cd27c001:image.png)

### 

---

## ▪ 성능 지표 & SLA 기준

> 아래 표는 각 성능 테스트에 대한 SLA입니다. 🔗[성능 테스트 기준](https://docs.google.com/spreadsheets/d/1e8LNYk1bJ4Kj9FAFixmPWQUegHEZanXB-SdNI_wVGUc/edit?gid=185219948#gid=185219948) 에서 더 자세히 확인할 수 있습니다.    모든 성능 테스트는 .jtl 결과를 Python 분석 스크립트로 자동 판정 가능합니다.
> 

---

### ▪ Load Test SLA 기준

| Metric | SLA |
| --- | --- |
| GET TPS | 초당 처리량 100건 이상 |
| P95 Response Time | 95% 응답 시간 2초 이내 |
| Error Rate | 1%미만 |
| Average | 평균 응답 시간 1초 미만 |
| Max   | 최대 응답 시간 3초 미만 |

> ⚙️ REQUIRE_GET=true 설정 시 GET 요청 TPS를 별도 검증
> 

---

### ▪ Spike Test SLA 기준

| Metric | SLA |
| --- | --- |
| GET TPS | 초당 처리량 50건 이상 |
| Max | 최대 응답 시간 5초 미만 |
| Error Rate | 2%미만 |

> 트래픽 급증/급감 상황에서도 응답 시간 변동성이 과도하지 않은 지를 중점적으로 검증
> 

---

### ▪ Soak Test SLA 기준

| Metric | SLA |
| --- | --- |
| 자원누수 | 종료 후 잔류 리소스 0개 |
| Response Time | 표준편차 500ms 이내 |
| Error Rate | 1% 미만 |

> 장시간 실행 테스트 특성 상 Load 테스트 대비 완화된 기준 적용
> 

---

## ▪ 실행 방법

### 1. 토큰 발급

> 성능 테스트용 Access Token 발급
> 

```bash
python -m scripts.get_token
```

> JMeter Header
> 
> 
> `Authorization: Bearer ${__P(ECI_ACCESS_TOKEN)}`
> 

---

### 2. JMeter 실행

> 테스트 실행
> 

```bash
bash performance/scripts/run_jmeter.sh ct_vm_get_load -250
```

- 결과 파일 생성 위치: `performance/result/`

---

### 3. 결과 분석

> SLA 기준 자동 판정
> 

```bash
py performance/scripts/analyze_result.py performance/result/ct_vm_get_load-250.jtl
```

> **Spike 테스트**는  **analyze_spike_result.py**,                                                                                                       **Soak 테스트**는 **analyze_soak_result.py** 스크립트 사용
> 

---

## ▪ 결과 예시

### analyze_result.py 출력 예시

### 📸 Load Test 실행 결과 (ct_vm_get_load.jmx)

![image.png](attachment:b24347fe-8617-4766-9bed-781211c47058:image.png)

✅ **SLA 충족 시 → PASS**

---

### 📸 Load Test 실행 결과 (SLA 미충족 사례)

![image.png](attachment:b46dfdc6-a52c-4511-8873-0b85958b5315:image.png)

❌ **SLA 미충족 시 → ERROR**

> 📌 ERROR 결과는 테스트 실패를 의미하지 않으며,
> 
> 
> 테스트 목적 상 허용 가능한 범위인지 여부를 분석하여
> 
> **성능 병목 지점 및 개선 포인트 도출**에 활용한다.
> 

---

## ▪ 리포트 확인

> HTML 성능 리포트 위치
> 

```
performance/report/ct_vm_get_load-250/
```

- JMeter Dashboard 기반 시각화 제공

---

## ▪테스트 후 정리 (Cleanup)

> 동적 리소스 정리를 위해 JENKINS에서는 외부 cleanup 방식
 로컬에서는 JMeter tearDown + Groovy 기반 정리 방식을 채택
> 

```bash
python performance/cleanup/cleanup_entry.py
```

---

## ▪ 성능 테스트 결과 요약

> ✔️ JMeter + Python 기반 성능 테스트 자동화
> 
> 
> ✔️ Load / Spike / Soak 테스트별 **분리된 SLA 기준 적용**
> 
> ✔️ PASS / FAIL 자동 판정 구조
> 
> ✔️ CI/CD(Jenkins) 연동 가능한 재현성 높은 성능 테스트 체계
>