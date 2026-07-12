def generate_reply(user_text):
    """
    クラウド版JARVISの返事生成ロジック
    喜敬の名前を呼び、映画版JARVIS風の落ち着いた敬語で短めに返す
    """

    prefix = "喜敬、"

    tone = create_calm_tone(user_text)
    polite = enforce_polite_style(tone)
    short_reply = shorten_for_mobile(polite)
    final_reply = reduce_friendliness(short_reply)

    return prefix + final_reply


def create_calm_tone(text):
    """
    映画版JARVISのような落ち着いた返事に整形する
    """
    return f"状況を確認しました。{text}について処理いたします。"


def enforce_polite_style(text):
    """
    語尾を「です」「ます」系に統一する（簡易）
    """
    if not text.endswith("です") and not text.endswith("ます"):
        text += "。"
    return text


def shorten_for_mobile(text):
    """
    スマホ版なので返事を短めにする
    """
    if len(text) > 60:
        return text[:60] + "。"
    return text


def reduce_friendliness(text):
    """
    フレンドリーさとツッコミを少なめにする
    """
    return text.replace("！", "。")
