import json, os
BASE='https://hdw-promo.pages.dev'
SITE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'review-hub')
REACT={'id':'react','type':'single','short':'First reaction','label':'Your first reaction','opts':['Love it','Like it','It’s OK','Not for me']}
NAME={'id':'name','type':'text','short':'From','label':'Your name (optional)','ph':'So they know who it’s from','auto':'name'}

def video(prefix, poster, dlname):
    return f'''<div class="screens">
      <figure class="tall">
        <video controls playsinline preload="metadata" poster="/{poster}-tall.jpg" src="/{prefix}-tall.mp4"></video>
        <figcaption><b>Phone version</b>For Instagram, TikTok, Facebook Reels and WhatsApp Status</figcaption>
        <a class="dl" href="/{prefix}-tall.mp4" download="{dlname}-phone.mp4">Download</a>
      </figure>
      <figure class="wide">
        <video controls playsinline preload="metadata" poster="/{poster}-wide.jpg" src="/{prefix}-wide.mp4"></video>
        <figcaption><b>Wide version</b>For YouTube, websites, Facebook posts and email</figcaption>
        <a class="dl" href="/{prefix}-wide.mp4" download="{dlname}-wide.mp4">Download</a>
      </figure>
    </div>'''

def grid(prefix, alt):
    return f'''<div class="grid">
      <figure><img src="/{prefix}Portrait_1080x1350.jpg" alt="{alt}, post size" loading="lazy"><figcaption><b>Post</b></figcaption></figure>
      <figure><img src="/{prefix}Story_1080x1920.jpg" alt="{alt}, story size" loading="lazy"><figcaption><b>Story</b></figcaption></figure>
      <figure><img src="/{prefix}Landscape_1920x1080.jpg" alt="{alt}, wide size" loading="lazy"><figcaption><b>Wide</b></figcaption></figure>
    </div>'''

PAGES=[
 dict(slug='promo', title='30-second promo video', h1='“Every dancer starts somewhere”', og='/illus-poster-tall.jpg',
   intro='A 30-second video inviting families to Saturday dance classes in Harlem. Please watch with the sound on, then tell us what you think.',
   body=video('illus','illus-poster','HDW-promo')+'<p class="optnote" style="margin-top:16px">The dancers and studio are illustrations.</p>',
   qs=[NAME, REACT,
     {'id':'signup','type':'single','short':'Would make a parent want to sign up','label':'Would this make a parent want to sign their child up?','opts':['Yes','Maybe','Not really']},
     {'id':'better','type':'multi','short':'Would make it better','label':'What would make it better?','hint':'Pick any','opts':['Nothing','Make it shorter','Different music','Clearer words','Different pictures'],'other':True}]),
 dict(slug='meet-ms-faye', title='Meet Ms. Faye', h1='Meet Ms. Faye', og='/faye-solo-poster-tall.jpg',
   intro='A 45-second film about Faye Yvette McQueen, founder of The Harlem Dancer’s Warehouse: from a shy kid at the Y to teaching Harlem’s dancers every Saturday. Please watch with the sound on.',
   body=video('faye-solo','faye-solo-poster','HDW-meet-ms-faye'),
   qs=[NAME, REACT,
     {'id':'signup','type':'single','short':'Would make a parent want to sign up','label':'Would this make a parent want their child to dance with Ms. Faye?','opts':['Yes','Maybe','Not really']},
     {'id':'better','type':'multi','short':'Would make it better','label':'What would make it better?','hint':'Pick any','opts':['Nothing','Make it shorter','Different music','More about the classes','Different photos'],'other':True}]),
 dict(slug='images', title='Ready-to-post images', h1='Ready-to-post images', og='/HDW_Social_Clean_Portrait_1080x1350.jpg',
   intro='Two styles of image for social media. Style 1 keeps it simple; Style 2 adds the class details. Which works better?',
   body='<h3 class="opt">Style 1: Simple and clean</h3>'+grid('HDW_Social_Clean_','Simple style: tap shoes, Every dancer starts somewhere, contact details and QR code')+
        '<h3 class="opt">Style 2: All the details</h3>'+grid('HDW_Social_','Detailed style: tap shoes, class list, ages, Register today, contact details and QR code'),
   qs=[NAME,
     {'id':'pick','type':'single','short':'Prefers','label':'Which style do you like better?','opts':['Style 1 · Simple and clean','Style 2 · All the details','Both work']},
     {'id':'clear','type':'single','short':'Clear what to do next','label':'Is it clear what to do next?','opts':['Yes','Mostly','No']},
     {'id':'better','type':'multi','short':'Would make it better','label':'What would make it better?','hint':'Pick any','opts':['Nothing','Bigger text','Less text','A different photo','Different colors'],'other':True}]),
 dict(slug='story-posts', title='Ms. Faye’s story: posts', h1='Ms. Faye’s story, as posts', og='/Faye_Carousel_1.jpg',
   intro='A 4-image carousel that introduces Ms. Faye, and a year-end giving post. Swipe through them like you would on Instagram.',
   body='''<div class="grid4">
      <figure><img src="/Faye_Carousel_1.jpg" alt="Slide 1: Meet Ms. Faye. She was a shy kid." loading="lazy"></figure>
      <figure><img src="/Faye_Carousel_2.jpg" alt="Slide 2: At 12, she was teaching the kids on her block." loading="lazy"></figure>
      <figure><img src="/Faye_Carousel_3.jpg" alt="Slide 3: Every Saturday, right here in Harlem." loading="lazy"></figure>
      <figure><img src="/Faye_Carousel_4.jpg" alt="Slide 4: Every dancer starts somewhere. Start with Ms. Faye. Register today." loading="lazy"></figure>
    </div>
    <h3 class="opt">Year-end giving post</h3>
    <div class="giving"><figure><img src="/Faye_Giving_Post.jpg" alt="Giving post: Someone believed in a shy kid. Now she believes in Harlem’s. Give by December 31." loading="lazy"></figure></div>''',
   qs=[NAME, {**REACT,'short':'Carousel: first reaction','label':'The carousel: your first reaction'},
     {'id':'more','type':'single','short':'Want to learn more about the school','label':'Does it make you want to learn more about the school?','opts':['Yes','Maybe','No']},
     {'id':'give','type':'single','short':'Giving post would make them give','label':'Would the giving post make you want to give?','opts':['Yes','Maybe','No']},
     {'id':'better','type':'multi','short':'Would make it better','label':'What would make them better?','hint':'Pick any','opts':['Nothing','Fewer words','Bigger text','Different photos'],'other':True}]),
 dict(slug='website', title='New website: two looks', h1='A new website, in two looks', og='/look-a.jpg',
   intro='Two designs for The Harlem Dancer’s Warehouse website. Open each one, click around (classes, teachers, the recital), then tell us which you prefer.',
   body='''<div class="looks">
      <article class="look">
        <img src="/look-a.jpg" alt="Look A, The Warehouse: bold black, red and cream design" loading="lazy">
        <h3>Look A · The Warehouse</h3>
        <p>Bold lettering in black, red and cream.</p>
        <div class="btns"><a class="dl" href="https://hdw-review.pages.dev/a-home.html" target="_blank" rel="noopener">Open Look A ↗</a><a class="ghost" href="https://hdw-review.pages.dev/a-phone.html" target="_blank" rel="noopener">On a phone ↗</a></div>
      </article>
      <article class="look">
        <img src="/look-b.jpg" alt="Look B, Every Saturday: friendly colorful design" loading="lazy">
        <h3>Look B · Every Saturday</h3>
        <p>Friendly and colorful, with a color for each class.</p>
        <div class="btns"><a class="dl" href="https://hdw-review.pages.dev/b-home.html" target="_blank" rel="noopener">Open Look B ↗</a><a class="ghost" href="https://hdw-review.pages.dev/b-phone.html" target="_blank" rel="noopener">On a phone ↗</a></div>
      </article>
    </div>''',
   qs=[NAME,
     {'id':'pick','type':'single','short':'Prefers','label':'Which look do you prefer?','opts':['Look A · The Warehouse','Look B · Every Saturday','Both are good','Not sure']},
     {'id':'easy','type':'single','short':'Easy to find a class','label':'Was it easy to find a class for a child?','opts':['Yes','Mostly','No']},
     {'id':'better','type':'multi','short':'Would make it better','label':'What would make it better?','hint':'Pick any','opts':['Nothing','Less writing','Bigger text','More photos','Simpler menus'],'other':True}]),

 dict(slug='logo', title='A new logo', h1='A new logo: “This way up”', og='/brand/a-avatar.jpg',
   intro='A new logo for The Harlem Dancer’s Warehouse, drawn two ways to match each website look. Read the idea, look at how it works in real life, then tell us what you think.',
   body=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo_body.html')).read(),
   qs=[NAME, REACT,
     {'id':'idea','type':'single','short':'Idea makes sense','label':'Does the idea make sense once you’ve read it?','opts':['Yes','Partly','No']},
     {'id':'retire','type':'single','short':'Retire the current logo','label':'Is it OK to retire the current two-dancers logo?','opts':['Yes',{'label':'Keep something from it','ask':'What should we keep?'},'Not yet']},
     {'id':'tagline','type':'single','short':'Keep “Where Harlem Meets Dance”','label':'Keep the line “Where Harlem Meets Dance”?','opts':['Yes',{'label':'Change it','ask':'What should it say?'}]},
     {'id':'better','type':'multi','short':'Would make it better','label':'What would make it better?','hint':'Pick any','opts':['Nothing','More playful','Simpler','Show a dancer more clearly','Different colors'],'other':True}]),
]

for p in PAGES:
    cfg={'key':'hdw-share-'+p['slug'],'header':'Feedback on: '+p['title']+' (The Harlem Dancer’s Warehouse)','subject':'Feedback',
         'sendLabel':'Send your thoughts to whoever shared this',
         'waHint':'WhatsApp is opening. Choose the person who shared this with you and press send.',
         'emailHint':'Your email app is opening. Add the email of the person who shared this and press send.',
         'order':['main'],'forms':{'main':{'title':p['title'],'short':p['title'],'heading':'What do you think?','hint':'Tap any answers that fit. It takes less than a minute.','qs':p['qs']}}}
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']} · The Harlem Dancer’s Warehouse</title>
<meta name="robots" content="noindex">
<meta name="description" content="{p['intro']}">
<meta property="og:title" content="{p['title']} · The Harlem Dancer’s Warehouse">
<meta property="og:description" content="{p['intro']}">
<meta property="og:image" content="{BASE}{p['og']}">
<meta property="og:url" content="{BASE}/{p['slug']}/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,400&family=Montserrat:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="band hero">
  <div class="wrap">
    <div class="brand"><i></i>THE HARLEM DANCER’S WAREHOUSE</div>
    <h1>{p['h1']}</h1>
    <p>{p['intro']}</p>
    <div class="share" data-url="/{p['slug']}/" data-title="{p['title']} · The Harlem Dancer’s Warehouse" data-label="Share this page:"></div>
  </div>
</header>
<main>
<section class="band sec">
  <div class="wrap">
    {p['body']}
    <div class="fb" data-fb="main"></div>
  </div>
</section>
</main>
<section class="band cta">
  <div class="wrap">
    <h2>The Harlem Dancer’s Warehouse</h2>
    <p>Saturday dance classes for kids 2½ to teens in Central Harlem.</p>
    <a class="dl" href="https://www.theharlemdancerswarehouse.org" target="_blank" rel="noopener">Visit the school’s website ↗</a>
  </div>
</section>
<footer><div class="wrap">Made as a gift for The Harlem Dancer’s Warehouse.</div></footer>
<script>window.HDW = {json.dumps(cfg, ensure_ascii=False)};</script>
<script src="/feedback.js"></script>
</body>
</html>
'''
    os.makedirs(f"{SITE}/{p['slug']}", exist_ok=True)
    open(f"{SITE}/{p['slug']}/index.html",'w').write(html)
    print('wrote', p['slug'])
