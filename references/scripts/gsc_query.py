#!/usr/bin/env python3
"""
GSC API sorgu araci -- universal-seo skill'inin GSC modulu (references/gsc.md
"Katman 1a") icin. Tarayici gerekmeden servis hesabiyla gercek Search Console
verisi ceker.

KAPSAM (gercek Search Console API'nin sagladigi -- gsc.md'deki checklist'in
TAMAMI degil, bkz gsc.md "Veri katmani: API vs tarayici"):
  - search_analytics : Performans raporu (sorgu/sayfa/ulke/cihaz/tarih/
                        searchAppearance kirilimlari) -- gsc.md SS3, 3.7
  - sitemaps          : Site Haritalari raporu -- gsc.md SS4
  - inspect           : Tekil URL indeks/mobil/canonical durumu + richResultsResult
                        (verdict/detectedItems, ayri cagri gerekmez) -- gsc.md SS2
  - list_sites        : Servis hesabinin erisimi olan mulkleri listeler -- yeni site
                        eklerken 403 almadan once erisimi preflight dogrulamak icin

KAPSAM DISI (API'de yok, Katman 1b/tarayici gerekir):
  guvenlik sorunlari, manuel islemler, AI opt-out toggle, CWV saha raporu,
  HTTPS raporu, Gen-AI Performans Raporu, SS2'nin toplu "neden" tablosu.

Kimlik dosyasi konumu (sirayla denenir):
  1. $GSC_SERVICE_ACCOUNT_KEY_PATH ortam degiskeni
  2. ~/.config/universal-seo-gsc/key.json

Kurulum:
  pip install google-auth google-api-python-client

Search Console'da bu servis hesabinin (key dosyasindaki client_email) hedef
mulke en az "Kisitli" yetkiyle Kullanicilar ve Izinler'den eklenmis olmasi
gerekir -- aksi halde 403 doner.

Kullanim:
  python3 gsc_query.py --site sc-domain:example.com --action search_analytics \\
      --start 2026-05-01 --end 2026-08-01 --dimensions query,page --row-limit 20

  python3 gsc_query.py --site sc-domain:example.com --action sitemaps

  python3 gsc_query.py --site sc-domain:example.com --action inspect \\
      --url https://example.com/

  # yeni site eklerken erisim preflight kontrolu (--site gerekmez):
  python3 gsc_query.py --action list_sites

  # SS3.7 sorgu-sayfa eslesmesi -- belirli bir sorguya filtrele:
  python3 gsc_query.py --site sc-domain:example.com --action search_analytics \\
      --start 2026-07-01 --end 2026-08-01 --dimensions page \\
      --query-filter "ornek sorgu"
"""
import argparse
import json
import os
import sys
from pathlib import Path

try:
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
except ImportError:
    print(
        "HATA: google-auth / google-api-python-client kurulu degil.\n"
        "Kurulum: pip install google-auth google-api-python-client",
        file=sys.stderr,
    )
    sys.exit(1)

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]


def _key_path() -> Path:
    env_path = os.environ.get("GSC_SERVICE_ACCOUNT_KEY_PATH")
    if env_path:
        return Path(env_path)
    return Path.home() / ".config" / "universal-seo-gsc" / "key.json"


def _service():
    key_path = _key_path()
    if not key_path.exists():
        print(
            f"HATA: service account key bulunamadi: {key_path}\n"
            f"Ya $GSC_SERVICE_ACCOUNT_KEY_PATH ortam degiskenini ayarlayin "
            f"ya da anahtari bu yola koyun.",
            file=sys.stderr,
        )
        sys.exit(1)
    creds = service_account.Credentials.from_service_account_file(
        str(key_path), scopes=SCOPES
    )
    return build("searchconsole", "v1", credentials=creds)


def cmd_search_analytics(args):
    service = _service()
    body = {
        "startDate": args.start,
        "endDate": args.end,
        "dimensions": args.dimensions.split(",") if args.dimensions else [],
        "rowLimit": args.row_limit,
    }
    if args.query_filter:
        body["dimensionFilterGroups"] = [
            {
                "filters": [
                    {
                        "dimension": "query",
                        "operator": "equals",
                        "expression": args.query_filter,
                    }
                ]
            }
        ]
    resp = service.searchanalytics().query(siteUrl=args.site, body=body).execute()
    print(json.dumps(resp, indent=2, ensure_ascii=False))


def cmd_sitemaps(args):
    service = _service()
    resp = service.sitemaps().list(siteUrl=args.site).execute()
    print(json.dumps(resp, indent=2, ensure_ascii=False))


def cmd_list_sites(args):
    service = _service()
    resp = service.sites().list().execute()
    print(json.dumps(resp, indent=2, ensure_ascii=False))


def cmd_inspect(args):
    service = _service()
    body = {"inspectionUrl": args.url, "siteUrl": args.site}
    resp = service.urlInspection().index().inspect(body=body).execute()
    print(json.dumps(resp, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description="GSC API sorgu araci")
    parser.add_argument(
        "--site", help="or. sc-domain:example.com (list_sites icin gerekmez)"
    )
    parser.add_argument(
        "--action",
        required=True,
        choices=["search_analytics", "sitemaps", "inspect", "list_sites"],
    )
    parser.add_argument("--start", help="YYYY-MM-DD (search_analytics)")
    parser.add_argument("--end", help="YYYY-MM-DD (search_analytics)")
    parser.add_argument(
        "--dimensions",
        default="query",
        help="virgulle ayrik: query,page,country,device,date,searchAppearance",
    )
    parser.add_argument("--row-limit", type=int, default=20)
    parser.add_argument(
        "--query-filter", help="belirli bir sorguya filtrele (gsc.md SS3.7 icin)"
    )
    parser.add_argument("--url", help="inspect action icin tekil URL")
    args = parser.parse_args()

    if args.action == "list_sites":
        cmd_list_sites(args)
        return

    if not args.site:
        parser.error("--site gerekir (list_sites disindaki tum action'lar icin)")

    if args.action == "search_analytics":
        if not (args.start and args.end):
            parser.error("search_analytics --start ve --end gerektirir")
        cmd_search_analytics(args)
    elif args.action == "sitemaps":
        cmd_sitemaps(args)
    elif args.action == "inspect":
        if not args.url:
            parser.error("inspect --url gerektirir")
        cmd_inspect(args)


if __name__ == "__main__":
    main()
