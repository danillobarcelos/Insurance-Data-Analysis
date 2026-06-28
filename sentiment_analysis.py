import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


analyzer = SentimentIntensityAnalyzer()

def sentiment_score(text:str) -> float:

    if pd.isna(text) or str(text).strip() == "":
        return None
    
    compound = analyzer.polarity_scores(str(text))["compound"]
    normalized_score = (compound + 1 ) / 2

    return round(normalized_score, 4)

def feedback_file( input_path:str, output_path:str) -> None:
    
    df = pd.read_excel(input_path, sheet_name=0, header=0)

    required_columns = {"Customer Name", "Feedback"}

    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Colunas obrigatórias não encontradas. {missing}\n"
                         f"Usar colunas disponíveis: {list(df.columns)}")
    

    df["Feedback Score"] = df["Feedback"].apply(sentiment_score)

    df.to_excel(output_path, index=False, engine="openpyxl")

    print(f"{len(df)} linhas processadas. Arquivo salvo com sucesso em {output_path}")

if __name__ == "__main__":

    input = "Insurance+Customer+Feedback.xlsx"
    output = "InsuranceFeedbackScore.xlsx"

    feedback_file(input, output)