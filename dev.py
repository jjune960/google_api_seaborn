import pandas as pd

def get_summary_table(df, target_col):
    """
    연도와 지정한 컬럼(target_col)을 기준으로 인원(명)의 합계를 집계하여 표로 반환합니다.
    
    :param df: 원본 데이터프레임
    :param target_col: '자치구명', '성별', '교육훈련기관' 등 그룹화할 컬럼명
    :return: 집계된 데이터프레임 (표)
    """
    # 1. 사용자 요청에 따른 동적 그룹화 및 합계 계산
    summary_df = df.groupby(['연도', target_col])['인원(명)'].sum().reset_index()
    
    # 2. 인원수가 많은 순서대로 정렬 (선택 사항: 연도 오름차순 -> 인원 내림차순)
    summary_df = summary_df.sort_values(by=['연도', '인원(명)'], ascending=[True, False])
    
    return summary_df

# --- 사용 예시 ---

# 1. 자치구별로 표 만들기
# result_gu = get_summary_table(df, '자치구명')
# print(result_gu)

# 2. 성별로 표 만들기
# result_gender = get_summary_table(df, '성별')
# print(result_gender)

# 3. 교육훈련기관별로 표 만들기
# result_inst = get_summary_table(df, '교육훈련기관')
# print(result_inst)