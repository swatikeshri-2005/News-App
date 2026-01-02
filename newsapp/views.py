from django.shortcuts import render # type: ignore  # noqa: F401
from newsapi import NewsApiClient # type: ignore  # noqa: F401

def index(request):
    newsapi = NewsApiClient(api_key='16ed5ffc36be48a7a6d117866265d754')  # noqa: F841
    top = newsapi.get_top_headlines(sources ='techcrunch')


    l = top['articles']  # noqa: E741
    desc =[]
    news =[]
    img =[]

    for i in range(len(l)):
        f = l[i]
        news.append(f['title'])
        desc.append(f['description'])
        img.append(f['urlToImage'])
    mylist = zip(news, desc, img)

    return render(request, 'index.html', context ={"mylist":mylist})