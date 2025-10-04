from django.shortcuts import render
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
import nltk

nltk.download('punkt')

def index(request):
    summary_result = ""
    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            parser = PlaintextParser.from_string(text, Tokenizer("english"))
            summarizer = LsaSummarizer()
            summary_sentences = summarizer(parser.document, 4)  # 4 sentences
            summary_result = " ".join([str(sentence) for sentence in summary_sentences])

    return render(request, "main\index.html", {"summary_result": summary_result})
