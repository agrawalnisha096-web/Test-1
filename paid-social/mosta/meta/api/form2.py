# Lead form v2: contact consent wording, optional marketing tick-box, prefilled email/company, no job title.
import sys,os,urllib.request,urllib.parse; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
if state.get("form_v2"): print("exists",state["form_v2"]); sys.exit()
q=[
 {"type":"CUSTOM","key":"staff_count","label":"How many staff does your business have?","options":[{"key":"under_10","value":"Under 10"},{"key":"10_50","value":"10–50"},{"key":"51_200","value":"51–200"},{"key":"200_plus","value":"200+"}]},
 {"type":"CUSTOM","key":"business_type","label":"Which best describes your business?","options":[{"key":"importer_wholesaler","value":"Importer or wholesaler"},{"key":"manufacturer","value":"Manufacturer"},{"key":"retail","value":"Retail"},{"key":"broking","value":"Mortgage or insurance broking"},{"key":"advice","value":"Financial advice"},{"key":"other","value":"Other"}]},
 {"type":"CUSTOM","key":"biggest_cost","label":"What's costing you most right now?","options":[{"key":"manual_orders","value":"Orders and invoices typed in by hand"},{"key":"no_margin","value":"No clear margin by product or customer"},{"key":"commission","value":"Commission reconciliation"},{"key":"slow_reporting","value":"Slow month-end reporting"},{"key":"systems","value":"Systems that don't talk"},{"key":"something_else","value":"Something else"}]},
 {"type":"CUSTOM","key":"timing","label":"When would you like this sorted?","options":[{"key":"now","value":"Now"},{"key":"quarter","value":"This quarter"},{"key":"six_months","value":"Within 6 months"},{"key":"exploring","value":"Just exploring"}]},
 {"type":"FULL_NAME"},{"type":"EMAIL"},{"type":"PHONE"},{"type":"COMPANY_NAME"}]
calc="https://mostagroup.com/services/process-automation/?utm_source=facebook&utm_medium=paid_social&utm_campaign=lead_form_thank_you"
d={"name":"Mosta – Free Business Improvement Review v2","locale":"EN_US","is_optimized_for_quality":"true","block_display_for_non_targeted_viewer":"true",
 "questions":q,"privacy_policy":{"url":"https://mostagroup.com/privacy/","link_text":"Privacy policy"},
 "custom_disclaimer":{"title":"How we'll use your details","body":{"text":"By submitting, you agree that Mosta Group AI may contact you by phone and email about your free review. We handle your details as set out in our privacy policy."},
   "checkboxes":[{"key":"marketing_optin","text":"Also send me occasional emails with ideas on AI, automation and reporting (optional). Unsubscribe any time.","is_required":False,"is_checked_by_default":False}]},
 "context_card":{"title":"Free Business Improvement Review","style":"PARAGRAPH_STYLE","content":["30 minutes with a business adviser. We'll tell you honestly where AI, automation or better reporting would pay back."],"button_text":"Continue"},
 "thank_you_page":{"title":"Thanks, we've got your request","body":"Someone from the Mosta Group AI team will call or email you the same business day. If your business has fewer than 10 staff, we'll send you our cost calculator rather than book a review.","button_type":"VIEW_WEBSITE","button_text":"Try the cost calculator","website_url":calc},
 "follow_up_action_url":calc}
pt=call(PAGE+"?fields=access_token")["access_token"]
enc={k:(json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else str(v)) for k,v in d.items()}; enc["access_token"]=pt
try: r=json.loads(urllib.request.urlopen(urllib.request.Request(f"{G}/{PAGE}/leadgen_forms",data=urllib.parse.urlencode(enc).encode())).read())
except urllib.error.HTTPError as e: r=json.loads(e.read()); print("ERROR",r["error"].get("message"),r["error"].get("error_user_msg"))
if "id" in r:
    state["form_v2"]=r["id"]; save(); print("form_v2",r["id"])
    v=call(r["id"]+"?fields=name,status,questions{key,type},legal_content,is_optimized_for_quality,privacy_policy_url")
    print(json.dumps(v)[:900])
