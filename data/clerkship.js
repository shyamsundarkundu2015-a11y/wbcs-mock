/* Clerkship folder-এর mock তালিকা। data/index.js বদলাতে হয় না। */
(function () {
const list = [
 {
  "group": "Clerkship",
  "subject": "Full-Length",
  "chapter": "",
  "mode": "section",
  "scope": "",
  "id": "clrk1",
  "stage": "Prelims",
  "title": "WBPSC Clerkship Prelims Mock Test 1",
  "exam": "PSC Clerkship Prelims",
  "minutes": 90,
  "counts": {
   "gk": 40,
   "math": 30,
   "english": 30
  }
 },
 {
  "group": "Clerkship",
  "subject": "Full-Length",
  "chapter": "",
  "mode": "section",
  "scope": "",
  "id": "clmain1",
  "stage": "Mains",
  "title": "WBPSC Clerkship Part-II (Main) Mock Test 1",
  "exam": "PSC Clerkship Mains",
  "minutes": 60,
  "marks": 100,
  "page": "clerkship-main1.html",
  "counts": {
   "English": 3,
   "বাংলা": 3
  }
 },
 {
  "group": "Clerkship",
  "subject": "Full-Length",
  "chapter": "",
  "mode": "section",
  "scope": "",
  "id": "clrk2",
  "stage": "Prelims",
  "title": "WBPSC Clerkship Prelims Mock Test 2",
  "exam": "PSC Clerkship Prelims",
  "minutes": 90,
  "counts": {
   "gk": 40,
   "math": 30,
   "english": 30
  }
 }
];
const ids = list.map((m) => m.id);
window.MOCK_INDEX = (window.MOCK_INDEX || []).filter((m) => !ids.includes(m.id)).concat(list);
})();
