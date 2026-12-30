/* SuziQ 사업자 정보 — 사업자등록증이 나오면 이 파일만 채우면 됩니다.
   비어 있는 칸은 화면에 표시되지 않습니다. regNo(사업자등록번호)가 비어 있으면 "사업자 등록 준비 중"으로 표시됩니다.
   근거: 전자상거래법 제10조(사이버몰 운영자 표시), 개인정보보호법 제30조(처리방침), 제31조(보호책임자) */
window.SUJI_BIZ = {
  brand: "SuziQ",
  name: "풍년",        // 상호 (사업자등록증 그대로)
  owner: "임철희",       // 대표자 성명
  regNo: "816-02-04365",       // 사업자등록번호 예: "123-45-67890"
  taxType: "일반과세자",
  ecommerce: "제2026-다산-1012호",   // 통신판매업 신고번호 (남양주시 다산1동, 2026-11-19 신고증 발급)
  address: "경기도 남양주시 경춘로 490, 1동 10층 10080호(다산동, 힐스테이트지금디포레)",     // 사업장 주소
  tel: "010-6290-3652",         // 고객 문의 전화
  email: "chulheelim30@gmail.com",       // 고객 문의·개인정보 문의 이메일
  privacyOfficer: "임철희 (대표)", // 개인정보 보호책임자 (보통 대표자 본인)
  // 새 주소는 Cloudflare Pages, 옛 주소(github.io)는 GitHub Pages가 화면을 내보냄
  hosting: /pungnyeon\.kr$|pages\.dev$/.test(location.hostname) ? "Cloudflare Pages (Cloudflare, Inc.)" : "GitHub Pages (GitHub, Inc.)"
};
