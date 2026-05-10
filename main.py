import discord
from dotenv import load_dotenv
from discord.ext import commands, tasks
import requests
from datetime import datetime, timezone
import time
import json
import os
from keep_alive import keep_alive

load_dotenv()

token = os.getenv('DISCORD_TOKEN')
CHANNEL_ID         = 1241374630988611637

MOTS_CLES = ["lot pokemon"]
INTERVALLE_MINUTES = 5

VINTED_API = "https://www.vinted.fr/api/v2/catalog/items"

HEADERS_VINTED = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "fr-FR,fr;q=0.9",
    "Referer": "https://www.vinted.fr/",
    "Cookie": "v_udt=VTRLTnZ0NjB4TWVUT3pRakY2bEVaZ1pTNXpUNS0tUkFaRDkyK0d2OTMvVmFxdS0tNm1lR0VaRGIydkJ6UEZjZGJXM2lWZz09; anonymous-locale=en-us-fr; OptanonAlertBoxClosed=2026-01-28T21:14:32.893Z; eupubconsent-v2=CQevKJgQevKJgAcABBENCPFgAAAAAEPgAAwILNtR_G__bWlr-Tb3afpkeYxP99hr7sQxBgbJk24FzLvW7JwSx2E5NAzatqIKmRIAu3TBIQNlHJDURVCgKIgFryDMaEyUoTNKJ6BkiBMRI2JYCFxvm4pjWQCY4vr99lc1mB-N7dr82dzyy4hHn3a5_2S1UJCcIYetDfn8ZBKT-9IEd_x8v4v4_EbpE2-eS1n_pGvp4jd-YlM_dBmxt-TSffzPn_frk_e7X_vc_n3zv84XH77v_4LMgAmGhUQRlkQABAoGAECABQVhABQIAgAASBogIATBgQ5AwAXWEyAEAKAAYIAQAAgwABAAAJAAhEAFABAIAQIBAoAAwAIAgIAGBgADABYiAQAAgOgYpgQQCBYAJGZVBpgSgAJBAS2VCCQBAgrhCEWeAQQIiYKAAAEAAoAAAB4LAQkkBKxIIAuIJoAACAAAKIECBFIWYAgoDNFoKwJOAyNMAwfMEySnQZAEwQkZBkQm_CYeKQogAAAA.YAAACHwAAAAA.ILNtR_G__bXlv-Tb36fpkeYxf99hr7sQxBgbJs24FzLvW7JwS32E7NEzatqYKmRIAu3TBIQNtHJjURVChKIgVrzDsaEyUoTtKJ-BkiDMRY2JYCFxvm4pjWQCZ4vr_91d9mT-N7dr-2dzyy5hnv3a9_-S1UJicKYetHfn8ZBKT-_IU9_x-_4v4_MbpE2-eS1v_tGvt43d-4tP_dpuxt-Tyffz___f72_e7X__c__33_-_Xf_7__4A; OTAdditionalConsentString=1~43.55.61.70.83.89.93.108.117.122.124.135.143.144.147.149.159.192.196.211.228.230.239.259.266.286.291.311.320.322.323.327.367.371.385.407.415.424.430.436.445.486.491.494.495.522.523.540.550.560.568.574.576.584.587.591.737.803.820.839.864.899.904.922.938.959.979.981.985.1003.1027.1031.1046.1051.1053.1067.1092.1095.1097.1099.1107.1109.1135.1143.1149.1152.1162.1166.1186.1188.1205.1215.1226.1227.1230.1252.1268.1270.1276.1284.1290.1301.1307.1312.1329.1345.1356.1403.1415.1416.1421.1423.1440.1449.1455.1495.1512.1516.1525.1540.1548.1555.1558.1570.1577.1579.1583.1584.1603.1616.1638.1651.1653.1659.1667.1677.1678.1682.1697.1699.1703.1712.1716.1721.1725.1732.1745.1750.1765.1782.1786.1800.1810.1825.1827.1832.1838.1840.1842.1843.1845.1859.1870.1878.1880.1889.1917.1929.1942.1944.1962.1963.1964.1967.1968.1969.1978.1985.1987.2003.2027.2035.2039.2047.2052.2056.2064.2068.2072.2074.2088.2090.2103.2107.2109.2115.2124.2130.2133.2135.2137.2140.2147.2156.2166.2177.2186.2205.2213.2216.2219.2220.2222.2225.2234.2253.2275.2279.2282.2309.2312.2316.2322.2325.2328.2331.2335.2336.2343.2354.2358.2359.2370.2376.2377.2387.2400.2403.2405.2407.2411.2414.2416.2418.2425.2440.2447.2461.2465.2468.2472.2477.2484.2486.2488.2498.2510.2517.2526.2527.2532.2535.2542.2552.2563.2564.2567.2568.2569.2571.2572.2575.2577.2583.2584.2596.2604.2605.2608.2609.2610.2612.2614.2621.2627.2628.2629.2633.2636.2642.2643.2645.2646.2650.2651.2652.2656.2657.2658.2660.2661.2669.2670.2677.2681.2684.2687.2690.2695.2698.2713.2714.2729.2739.2767.2768.2770.2772.2784.2787.2791.2792.2798.2801.2805.2812.2813.2816.2817.2821.2822.2827.2830.2831.2833.2834.2838.2839.2844.2846.2849.2850.2852.2854.2860.2862.2863.2865.2867.2869.2874.2875.2876.2878.2880.2881.2882.2884.2886.2887.2888.2889.2891.2893.2894.2895.2897.2898.2900.2901.2908.2909.2916.2917.2918.2920.2922.2923.2927.2929.2930.2931.2940.2941.2947.2949.2950.2956.2958.2961.2963.2964.2965.2966.2968.2973.2975.2979.2980.2981.2983.2985.2986.2987.2994.2995.2997.2999.3000.3002.3003.3005.3008.3009.3010.3012.3016.3017.3018.3019.3028.3034.3038.3043.3052.3053.3055.3058.3059.3063.3066.3068.3070.3073.3074.3075.3076.3077.3089.3090.3093.3094.3095.3097.3099.3100.3106.3109.3112.3117.3119.3126.3127.3128.3130.3135.3136.3145.3150.3151.3154.3155.3163.3167.3172.3173.3182.3183.3184.3185.3187.3188.3189.3190.3194.3196.3209.3210.3211.3214.3215.3217.3222.3223.3225.3226.3227.3228.3230.3231.3234.3235.3236.3237.3238.3240.3244.3245.3250.3251.3253.3257.3260.3270.3272.3281.3288.3290.3292.3293.3296.3299.3300.3306.3307.3309.3314.3315.3316.3318.3324.3328.3330.3331.3531.3731.3831.4131.4531.4631.4731.4831.5231.6931.7235.7831.7931.8931.9731.10231.10631.10831.11031.11531.13632.14034.14133.14237.14332.15731.16831.16931.21233.23031.25131.25931.26031.26631.26831.27731.27831.28031.28731.28831.29631.32531.33931.34231.34631.36831.39131.39531.40632.41131.41531.43631.43731.43831.45931.46031.47232.47531.48131.49231.49332.49431.50831.52831; domain_selected=true; anon_id=6ac07870-7c9a-4791-ad3c-f031cc32eb19; is_shipping_fees_applied_info_banner_dismissed=false; sharedid=64dd6c02-9578-483b-959b-ae1979715ef6; sharedid_cst=r%2FnpFQ%3D%3D; last_user_id=1; anonymous-iso-locale=en-US; non_dot_com_www_domain_cookie_buster=1; consent_version=eu; ab.optOut=This-cookie-will-expire-in-2027; __mggpc__=0; monetixads-user-session=25010064645373614700053736514864153632; __eoi=ID=00c99c85dfc91deb:T=1769634908:RT=1778434386:S=AA-AfjZl8eTI_HBqaYl-acTe-HV7; v_uid=249570638; v_sid=de1ce47a-1778434490; user-locale=fr; user-iso-locale=fr-FR; cf_clearance=fBa4SnJMr_2RDPNCysLXVRP9lgrFeju1YiQgKA.JCyE-1778442512-1.2.1.1-blgfW3bnADoawRsHgUZrictKDZo9ztssf882jqIW6s5Mi7QD8FywJtT5SBV1sYxzB.1wS6IXxgSz_m9HkYLghwOfPCpO7CnVmLnAGA0OqC1ltkmOUT_jxj6FnQcfqtPMEb99WMFon1z6HKThYpskam4V5yQ7D_nuDNSQw1k.1PvzgTg1aOnYxg03QOgMAWKq6NIXuTQ8zHVE.htcyrPGLZscOaAc9Z6xoObUqAh2ZMTNzls_RyxJLRYMIfZXoGQB5aAohWcVm9XpQEU08DEA7gvZO5NwglIdhRICRlRv5sX6Gdmi3YU_4Nd93ssskzBoBPmpLGYPNMREWNiRVwJmjw; __cf_bm=B5vzKe6OzMrTIAF3.DPRqEHYmMg.EcPQuVAYzYGbEDg-1778442512.0487013-1.0.1.1-CJiO.HxvzFEoBfaAC7xzjwdOvkxV_qCXS3yu64KG1Px_vkcI3yy7wdaWfPiYywoZ7nv7MVy7tJUKtJ3pnE.PWBVJqM36YVAnG8yFFj_bgEvY9JXEcoJbTkNQCBkQZg96PNsduz3irX_x_7muUxaegw; refresh_token_web=eyJraWQiOiJFNTdZZHJ1SHBsQWp1MmNObzFEb3JIM2oyN0J1NS1zX09QNVB3UGlobjVNIiwiYWxnIjoiUFMyNTYifQ.eyJhY2NvdW50X2lkIjoxOTA1NDQ1MjksImFwcF9pZCI6NCwiYXVkIjoiZnIuY29yZS5hcGkiLCJjbGllbnRfaWQiOiJ3ZWIiLCJleHAiOjE3NzkwNDczMTIsImlhdCI6MTc3ODQ0MjUxMiwiaXNzIjoidmludGVkLWlhbS1zZXJ2aWNlIiwibG9naW5fdHlwZSI6MywicHVycG9zZSI6InJlZnJlc2giLCJzY29wZSI6InVzZXIiLCJzaWQiOiJkZTFjZTQ3YS0xNzc4NDM0NDkwIiwic3ViIjoiMjQ5NTcwNjM4IiwiY2MiOiJGUiIsImFuaWQiOiI2YWMwNzg3MC03YzlhLTQ3OTEtYWQzYy1mMDMxY2MzMmViMTkiLCJhY3QiOnsic3ViIjoiMjQ5NTcwNjM4In19.NsZ8rutd6Fc4zi-uQa3rxtD3DXoLPjfve6EeaLTbQ3tnR19yjYn3G1MX0L_6OeXKj8Hqw_A2o58zTw2NSOAWal3ybtefR0zhJfTZmNuk5yfavEqUSB0alGETAhINwrE-bmVDfMdMxhMipd2ktyrjrMfk194xAsWn9VP6C7ssV3voObgr86K2Q1ZtUsrcY1MvJn-qTc1xSD3vkKFxLH0Sefz7ue7SdIBHHsbeHO-MfP7UB98DBAPy0m94Nn1XXlpp0zQft2nLgoSjMzqKyvb9g3CT2nSMwEXLC2-9kePWgNcHs5Yg0Ya9sV378za7_let3HTIAZ63Y8tAHlZZTjVPeQ; access_token_web=eyJraWQiOiJFNTdZZHJ1SHBsQWp1MmNObzFEb3JIM2oyN0J1NS1zX09QNVB3UGlobjVNIiwiYWxnIjoiUFMyNTYifQ.eyJhY2NvdW50X2lkIjoxOTA1NDQ1MjksImFwcF9pZCI6NCwiYXVkIjoiZnIuY29yZS5hcGkiLCJjbGllbnRfaWQiOiJ3ZWIiLCJleHAiOjE3Nzg0NDk3MTIsImlhdCI6MTc3ODQ0MjUxMiwiaXNzIjoidmludGVkLWlhbS1zZXJ2aWNlIiwibG9naW5fdHlwZSI6MywicHVycG9zZSI6ImFjY2VzcyIsInNjb3BlIjoidXNlciIsInNpZCI6ImRlMWNlNDdhLTE3Nzg0MzQ0OTAiLCJzdWIiOiIyNDk1NzA2MzgiLCJjYyI6IkZSIiwiYW5pZCI6IjZhYzA3ODcwLTdjOWEtNDc5MS1hZDNjLWYwMzFjYzMyZWIxOSIsImFjdCI6eyJzdWIiOiIyNDk1NzA2MzgifX0.yqvyJ63q9Et3ypIax76lPLay88RzAJkLcr-7nmLwSMO7I2oKPohoXGOK7FI8KcO8xjLVD3fIcRdYZmsNQdb-vQIr_5Q_qxIgg8KL5HtQxAFjIUcQUFOoGx61A6oOlTnP_Yb1cRexY3ImYuW_fCEyCJ843xmAc4_DCDcjoCqZdMWA7_zJ82tgoAEGkOe7uRt0yfWlH6obkie8gdsCzDLhQ5ucH-KxgVg2MX-OgFhLTKLJd9OIz4X_gvM5M1ffao6EgOgUDEN_m8T5CmH8wvrLNzlpZv6JUc3iMq_KNOL8LcO7eQXDx8w573hLKx9fWWUpnT8mc0ZwZSqxcOS2RM8VpA; banners_ui_state=SUCCESS; OptanonConsent=isGpcEnabled=0&datestamp=Sun+May+10+2026+21%3A48%3A36+GMT%2B0200+(heure+d%E2%80%99%C3%A9t%C3%A9+d%E2%80%99Europe+centrale)&version=202602.1.0&browserGpcFlag=0&isIABGlobal=false&consentId=249570638&isAnonUser=1&hosts=&interactionCount=1&landingPath=NotLandingPage&groups=C0001%3A1%2CC0002%3A0%2CC0003%3A0%2CC0004%3A0%2CC0005%3A0%2CV2STACK42%3A0%2CC0035%3A0%2CC0038%3A0&genVendors=V1%3A0%2C&intType=3&crTime=1769634873133&geolocation=FR%3BIDF&AwaitingReconsent=false&prevHadToken=0; viewport_size=358; _vinted_fr_session=NVhSNkhhU3hTWDJBMElsL2h6VzVnUGViNVM4Z1ZzVktKOEwzNUpxTFhDN25TM3pJbElHK0FqZHU5MzU0R1B3ajl1YXkyVEpBMnpIOVltMWdBa0hiTk5xbGJvWDZKZHdXUHNrd2VJZzh2ZGRNdUNSVG1hL0QyaktBMFE3WXlmYzlIRmxDYTJmWG5EV285Uit3dFU0V0M4S3NPTUM4c3RpTyttLzZCQlg2SVZoUVBYMHFqMDR3TDBVR1FqNEd3RS9YaXRYcnpmek5QR2xycGdhMHlVZ0hpV0UrMVV1WXkzNjVBdWV1d0VYcDVzU2NFNm5yZ3A0R0g2RTdoZmpoZEhHQkNvSEwvbG9Pa0ZjWDA3VnMyMTRpWDBWWDZHZXVaUGRjSVhGcWdIUzNzZ1VMUDlKU3g2eWIzd3hTT0RmWnpZb3ctLWY3QlB5SFB1RlVNdFE2OERCSHRMeEE9PQ%3D%3D--1e443fc8de7d4e0da6609fd815e24c117947c3bb; datadome=EkXotf5fnmrjronLb2jCb_OwYpR22Tp872ZJya5jLRKeoCypYd4SklfUKoBK~cTjeKfiAciGIs9C5qQ1Iz80hh1FDo7f3bMcsSJqh_YPZzPkyKM2WkCv_8_GRN31vwf",
}

def charger_vus():
    if os.path.exists("seen_items.json"):
        with open("seen_items.json", "r") as f:
            return set(json.load(f))
    return set()

def sauvegarder_vus(vus):
    with open("seen_items.json", "w") as f:
        json.dump(list(vus), f)

vus = charger_vus()

def chercher_vinted(keywords: str) -> list:
    params = {
        "search_text": keywords,
        "order":       "newest_first",
        "per_page":    30,
        "page":        1,
    }
    try:
        r = requests.get(VINTED_API, params=params, headers=HEADERS_VINTED, timeout=10)
        r.raise_for_status()
        return r.json().get("items", [])
    except Exception as e:
        print(f"[ERREUR Vinted] {keywords} -> {e}")
        return []

def creer_embed(item: dict, keywords: str) -> discord.Embed:
    titre    = item.get("title", "Sans titre")
    prix_raw = item.get("price", {})
    if isinstance(prix_raw, dict):
        prix = f"{float(prix_raw.get('amount', 0)):.2f} {prix_raw.get('currency_code', 'EUR')}"
    else:
        prix = f"{prix_raw} EUR"
    marque  = item.get("brand_title", "")
    taille  = item.get("size_title", "")
    url     = f"https://www.vinted.fr/items/{item.get('id')}"
    photo   = item.get("photo", {})
    img_url = photo.get("url", "") if isinstance(photo, dict) else ""
    ts      = item.get("created_at_ts")

    description = (
        f"**Prix :** {prix}\n"
        f"**Marque :** {marque or '-'}  |  **Taille :** {taille or '-'}\n"
        f"**Recherche :** `{keywords}`"
    )

    embed = discord.Embed(
        title       = titre,
        url         = url,
        description = description,
        color       = discord.Color.from_rgb(9, 182, 109),
        timestamp   = datetime.fromtimestamp(ts, tz=timezone.utc) if ts else datetime.now(timezone.utc),
    )
    if img_url:
        embed.set_image(url=img_url)
    embed.set_footer(text="Vinted Bot")
    return embed

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot connecte : {bot.user}")
    surveiller.start()

@tasks.loop(minutes=INTERVALLE_MINUTES)
async def surveiller():
    global vus
    channel = bot.get_channel(CHANNEL_ID)
    if channel is None:
        print("[ERREUR] Salon introuvable.")
        return

    nouvelles = 0
    for kw in MOTS_CLES:
        items = chercher_vinted(kw)
        for item in items:
            item_id = str(item.get("id"))
            if item_id not in vus:
                vus.add(item_id)
                embed = creer_embed(item, kw)
                await channel.send(embed=embed)
                nouvelles += 1
                time.sleep(0.5)

    sauvegarder_vus(vus)
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Scan - {nouvelles} nouvelle(s) annonce(s)")

@surveiller.before_loop
async def before_surveiller():
    await bot.wait_until_ready()

@bot.command(name="motscles")
async def lister_mots_cles(ctx):
    if not MOTS_CLES:
        await ctx.send("Aucun mot-cle defini. Utilise !setmotcle.")
        return
    lignes = [f"- `{kw}`" for kw in MOTS_CLES]
    await ctx.send("**Mots-cles surveilles :**\n" + "\n".join(lignes))

@bot.command(name="setmotcle")
async def set_mot_cles(ctx):
    await ctx.send("Quel mot-cle veux-tu ajouter ?")
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel
    try:
        msg = await bot.wait_for("message", check=check, timeout=30)
        MOTS_CLES.append(msg.content)
        await ctx.send(f"`{msg.content}` a bien ete ajoute comme mot-cle.")
    except TimeoutError:
        await ctx.send("Temps ecoule, commande annulee.")

@bot.command(name="scan")
async def scan_manuel(ctx):
    if not MOTS_CLES:
        await ctx.send("Aucun mot-cle defini, utilise !setmotcle d'abord.")
        return
    await ctx.send("Scan en cours...")
    await surveiller()

keep_alive()

if __name__ == "__main__":
    bot.run(token)