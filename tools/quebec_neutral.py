#!/usr/bin/env python3
"""Québec : textes neutres (décision de Chafik, 28 déc. 2026). Le conseil payé sur une demande au Québec exige une reconnaissance du ministre, distincte du permis du CCIC.
Ne jamais écrire que nous conseillons ou représentons pour le CSQ, le PSTQ, le PEQ ou le CAQ. La résidence permanente (IRCC) après le CSQ, elle, est notre service. Idempotent."""
import re, os
R = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')) + '/'
S = {
 'immigration-quebec-canada': [
  ("En consultation, nous regardons avec vous si votre profil correspond à un parcours de sélection par le Québec ou à une voie fédérale comme Entrée express, quels documents préparer et dans quel ordre agir.", "Une fois le CSQ obtenu, nous préparons avec vous la demande de résidence permanente auprès d'IRCC. Nous regardons aussi si une voie fédérale, comme Entrée express, convient à votre profil."),
  ("Avant toute décision, vérifiez avec nous leur situation à jour.", "Avant toute décision, vérifiez leur situation à jour."),
  ("Nous regardons avec vous ce qui s'applique à votre profil lors de la consultation.", "Prévoyez tôt un test de français reconnu.")],
 'en/immigrate-to-quebec': [
  ("At the consultation, we look with you at whether your profile fits a Quebec selection path or a federal route such as Express Entry, which documents to prepare and in what order to act.", "Once you have the CSQ, we prepare the permanent residence application to IRCC with you. We also look at whether a federal route, such as Express Entry, suits your profile."),
  ("Before any decision, check their current status with us.", "Before any decision, check their current status."),
  ("We look with you at what applies to your profile at the consultation.", "Plan a recognized French test early.")],
 'ar/immigrate-to-quebec': [
  ("خلال الاستشارة، ننظر معك فيما إذا كان ملفك يناسب مسار الاختيار من طرف كيبيك أو مسارًا فدراليًا مثل الدخول السريع، وما الوثائق التي ينبغي إعدادها وبأي ترتيب.", "بعد حصولك على CSQ، نُعدّ معك طلب الإقامة الدائمة لدى IRCC. وننظر أيضًا فيما إذا كان مسار فدرالي، مثل الدخول السريع، يناسب ملفك."),
  ("قبل أي قرار، تحقق معنا من وضعها المحدَّث.", "قبل أي قرار، تحقق من وضعها المحدَّث."),
  ("وننظر معك خلال الاستشارة فيما ينطبق على ملفك.", "لذلك خطط مبكرًا لاختبار فرنسية معترف به.")],
 'permis-etudes-canada-maroc': [("une étape provinciale s'ajoute (le CAQ) : nous la voyons avec vous en consultation si votre projet passe par là.", "une étape provinciale s'ajoute avant le permis d'études : le CAQ, délivré par le Québec.")],
 'en/study-permit': [("a provincial step is added (the CAQ): we go through it with you at the consultation if your plan goes that way.", "a provincial step is added before the study permit: the CAQ, issued by Quebec.")],
 'ar/study-permit-morocco': [("تُضاف خطوة إقليمية (شهادة قبول كيبيك، CAQ)، نشرحها معك خلال الاستشارة إذا كان مشروعك يمر عبرها.", "تُضاف خطوة إقليمية قبل تصريح الدراسة: شهادة قبول كيبيك (CAQ) التي تمنحها كيبيك.")]}
W = lambda t: r'[\s\u00a0\u202f]+'.join(re.escape(x) for x in re.split(r'\s+', re.sub(r' (?=[:;?!])', ' ', t))).replace("'", "(?:'|&\\#x27;|’)")
n = 0
for d, L in S.items():
    f = f'{R}{d}/index.html'; s = o = open(f, encoding='utf-8').read()
    for a, b in L:
        s, k = re.subn(W(a), lambda m: b, s)
        if not k and not re.search(W(b), s): raise SystemExit(f'quebec_neutral.py : phrase introuvable dans {d} : {a[:50]}')
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print('quebec_neutral :', n, 'fichiers')
