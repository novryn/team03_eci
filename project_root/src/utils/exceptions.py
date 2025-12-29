
##API 실행에 필요한 토큰 없음
class TokenNotProvidedError(Exception):
    pass


##UI로그인에 필요한 정보 없음
class UiCredentialNotProvidedError(Exception):
    pass


##UI 로그인 성공 후 토큰 추출 실패함
class UiTokenExtractionError(Exception):
    pass