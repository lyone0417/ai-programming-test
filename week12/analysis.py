from pathlib import Path

import pandas as pd


폴더 = Path(__file__).resolve().parent


def 정제(df):
    print("시작", len(df))

    df = df.dropna(subset=["점수"])
    print("점수 빈칸 제거 후", len(df))

    df = df.drop_duplicates().copy()
    print("완전 중복 제거 후", len(df))

    #df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("앞뒤 공백 정리 후", len(df))

    df = df[df["점수"].between(0, 100)]
    print("범위 밖 점수 제거 후", len(df))
    return df


def 반별평균(df):
    return df.groupby("반")["점수"].mean()


if __name__ == "__main__":
    원본 = pd.read_csv(폴더 / "scores_2026.csv")

    print("\n[원본 진단]")
    print("행과 열", 원본.shape)
    print("점수 빈칸", 원본["점수"].isna().sum())
    print("완전 중복", 원본.duplicated().sum())
    print("반 이름", 원본["반"].unique().tolist())
    print("과목 이름", 원본["과목"].unique().tolist())
    print("점수 최솟값과 최댓값", 원본["점수"].min(), 원본["점수"].max())

    print("\n[A. 성적 정제]")
    df = 정제(원본)
    print("정제 후 반", sorted(df["반"].unique()))
    print("정제 후 과목", sorted(df["과목"].unique()))

    print("\n[B. 수학만 필터링]")
    수학 = df[df["과목"] == "수학"]
    print("수학 기록 수", len(수학))

    print("\n[C. 반별 평균과 과목별·반별 평균]")
    print(반별평균(df).round(2))
    print(df.groupby(["과목", "반"])["점수"].mean().unstack().round(2))

    print("\n[D. 반별 통계]")
    print(df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2))

    print("\n[합계와 개수 검증]")
    print("반별 합계의 합 / 전체 합", df.groupby("반")["점수"].sum().sum(), df["점수"].sum())
    print("반별 개수의 합 / 전체 행", df.groupby("반")["점수"].count().sum(), len(df))

    print("\n[1반 수학 스팟 체크]")
    점수 = 수학.loc[수학["반"] == "1반", "점수"]
    print("1반 수학 개별 점수", 점수.tolist())
    print("개수", len(점수), "합계", 점수.sum(), "평균", 점수.mean())

    print("\n[mini.csv 손계산 대조]")
    미니 = 정제(pd.read_csv(폴더 / "mini.csv"))
    print(반별평균(미니))

def 반별평균(df):
    return df.groupby("반")["점수"].mean()
