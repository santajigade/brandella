#!/usr/bin/env python3
"""Delete Facebook Page posts by post id (the part after "<page>_"). Used by the manual workflow."""
import os, sys, urllib.error, urllib.parse, urllib.request
page, token = os.environ["FB_PAGE_ID"], os.environ["FB_PAGE_TOKEN"]
for pid in sys.argv[1:]:
    full = pid if "_" in pid else page + "_" + pid
    req = urllib.request.Request("https://graph.facebook.com/" + full + "?" + urllib.parse.urlencode({"access_token": token}), method="DELETE")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("Deleted Facebook post:", pid, r.read().decode()[:60])
    except urllib.error.HTTPError as e:
        print("Delete failed:", pid, e.code, e.read().decode()[:200])
