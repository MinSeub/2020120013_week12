import pandas as pd

df = pd.read_csv("scores_2026.csv")

def 정제(df):
    정제_df = df.copy()

    # 점수가 비어 있는 행을 삭제한다.
    정제_df = 정제_df.dropna(subset=["점수"])
    print("점수 결측 행 삭제 후:", len(정제_df))

    # 모든 열의 값이 같은 중복 행을 삭제한다.
    정제_df = 정제_df.drop_duplicates()
    print("중복 행 삭제 후:", len(정제_df))

    # 반과 과목 값의 앞뒤 공백을 제거한다.
    정제_df["반"] = 정제_df["반"].str.strip()
    정제_df["과목"] = 정제_df["과목"].str.strip()
    print("공백 제거 후:", len(정제_df))

    # 점수가 0 이상 100 이하인 행만 남긴다.
    정제_df = 정제_df[정제_df["점수"].between(0, 100)]
    print("유효 점수 행만 남긴 후:", len(정제_df))

    return 정제_df

정제된_df = 정제(df)
print("\n정제")
print(sorted(정제된_df["반"].unique()))
print(sorted(정제된_df["과목"].unique()))
print(정제된_df.describe())
print(정제된_df.shape)

print("\n필터링")
수학_df = 정제된_df[정제된_df["과목"] == "수학"]
print("수학 행 수:", len(수학_df))
print(len(수학_df))

df_2반_80점이상 = 정제된_df[(정제된_df["반"] == "2반") & (정제된_df["점수"] >= 80)]
print("2반이면서 80점 이상인 행 수:", len(df_2반_80점이상))

df_1반_90점이상 = 정제된_df[(정제된_df["반"] == "1반") & (정제된_df["점수"] >= 90)]
print("1반이면서 90점 이상인 행 수:", len(df_1반_90점이상))

print("\n그룹화")
반별_점수평균 = 정제된_df.groupby("반")["점수"].mean()
print(반별_점수평균)

과목_반별_점수평균 = 정제된_df.groupby(["과목", "반"])["점수"].mean()
print(과목_반별_점수평균)

print("\n통계")
def 반별평균(df):
    반별_통계 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
    print(반별_통계)
    return 반별_통계["mean"]

반별_평균 = 반별평균(정제된_df)
print(반별_평균)

print(정제된_df.groupby("반")["점수"].sum().sum())  # 7484.0
print(정제된_df["점수"].sum())                     # 7484.0

print(정제된_df.groupby("반")["점수"].count().sum())  # 100
print(len(정제된_df))                                # 100

스팟체크 = 정제된_df[
    (정제된_df["반"] == "1반") & (정제된_df["과목"] == "수학")
]["점수"]

print(스팟체크.tolist())  # [62, 69, 60, 54, 61, 59, 61, 54]
print(스팟체크.mean())    # 60.0
print(과목_반별_점수평균.loc[("수학", "1반")])  # 60.0

