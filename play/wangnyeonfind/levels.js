/* 단계 구성: n 판 크기, m 왕년이 수, owls 올빼미, hide 가린 숫자, want 난이도(1 쉬움, 2 보통, 3 어려움) */
const SPEC=[
 {n:4,m:2,want:1},{n:5,m:3,want:1},{n:5,m:4,want:1},{n:5,m:5,want:1},{n:6,m:6,want:1},{n:6,m:7,want:2},
 {n:5,m:4,owls:1,want:1},{n:6,m:6,owls:1,want:1},{n:6,m:7,owls:2,want:1},{n:6,m:7,owls:1,want:2},{n:7,m:8,owls:2,want:1},{n:7,m:9,owls:2,want:2},
 {n:5,m:4,owls:1,hide:2,want:1},{n:6,m:6,owls:1,hide:3,want:1},{n:6,m:7,owls:2,hide:3,want:2},{n:7,m:9,owls:2,hide:3,want:2},{n:7,m:9,owls:3,hide:5,want:2},{n:7,m:10,owls:2,hide:4,want:2},
 {n:7,m:9,owls:2,hide:4,want:3},{n:7,m:10,owls:3,hide:6,want:2},{n:8,m:11,owls:3,hide:4,want:2},{n:8,m:12,owls:3,hide:6,want:2},{n:8,m:12,owls:3,hide:6,want:3},{n:8,m:13,owls:4,hide:8,want:3}];
/* 요일별 오늘의 한 판 (월~일) */
const DAY=[{n:6,m:6,owls:1,hide:2,want:1},{n:6,m:7,owls:1,hide:2,want:2},{n:6,m:7,owls:2,hide:3,want:2},{n:7,m:9,owls:2,hide:3,want:2},{n:7,m:9,owls:2,hide:4,want:2},{n:7,m:10,owls:3,hide:5,want:2},{n:8,m:12,owls:3,hide:5,want:2}];
if(typeof module!=='undefined')module.exports={SPEC,DAY};
