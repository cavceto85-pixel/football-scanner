import urllib.request
exec(urllib.request.urlopen("PASTE_URL").read().decode(), {"__name__": "__main__"})

