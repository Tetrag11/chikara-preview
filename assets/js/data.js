/* Chikara LLC – front-end prototype data.
   All vehicles below (name, year, mileage, engine, price, photo) were taken from the
   live chikarausedvehicles.jp homepage on 2 Dec 2026. Fuel, transmission, colour,
   drive and chassis are display samples until the live stock feed is connected. */

const SITE = 'https://www.chikarausedvehicles.jp';
const VIMG = 'https://vimg.gabs.biz/QMV579/l/';
const NEWSIMG = 'https://cdn.gabs.biz/QMV579/news_manager/';
const TIMG = 'https://vimg.gabs.biz/QMV579/testimonials/s/';
const SPRITE_MID = SITE + '/images/home/spriteMid.png';
const SPRITE_TOP = SITE + '/images/home/spriteTop-3.png';

const CONTACT = {
  company: 'Chikara LLC',
  director: 'Yoshiki Kitada',
  address: '1607-13 Kamekubo, Fujimino City, Saitama, Japan, 356-0051',
  phone: '+81-70-6437-0854',
  whatsapp: '817064370854',
  fax: '+81-4-9210-5255',
  web1: 'www.chikarausedvehicles.jp',
  web2: 'www.chikarausedvehicles.com',
  chamber: 'Chamber Of Commerce - Yokohama',
  membership: '663504',
  jctLink: 'https://www.japanesecartrade.com/chikarallc/about-us.html/'
};

// [make, model, year, km, cc, priceUSD, image id, category, wasPriceUSD]
const RAW = {
  latest: [
    ['Mitsubishi','Canter','2020','103,000','2,990',16510,'1783662157422','trucks'],
    ['Nissan','Atlas','2006','95,000','1,990',5660,'1786095717288','trucks'],
    ['Mitsubishi','Rosa','2009','300,000','4,900',13510,'1788767681601','buses'],
    ['Toyota','Yaris X','2021','70,000','1,000',8500,'1778748794312','cars'],
    ['Toyota','Dyna','1992','55,000','3,660',12800,'1775462463366','trucks'],
    ['Isuzu','ELF','2008','150,000','3,000',8070,'1793605440295','trucks'],
    ['Honda','GB350','2021','2,000','348',3960,'1785224406146','bikes'],
    ['Mitsubishi','Canter','2009','147,000','3,000',6350,'1788508624881','trucks'],
    ['Toyota','Toyoace','2019','142,000','2,000',10470,'1794307878335','trucks'],
    ['Nissan','X-Trail','2015','122,000','2,000',6570,'1775707717745','cars']
  ],
  buses: [
    ['Toyota','Coaster','2000','248,000','4,200',20880,'1775203419330'],
    ['Mitsubishi','Rosa','1994','265,000','3,900',12250,'1788780092573'],
    ['Hino','Liesse','2006','301,000','4,700',9350,'1777962812246'],
    ['Nissan','Civilian','2012','87,000','4,500',10540,'1788845002254'],
    ['Nissan','Civilian','2004','51,000','4,160',18630,'1796197797505'],
    ['Mitsubishi','Rosa','2004','243,000','4,200',11920,'1781257424583'],
    ['Mitsubishi','Rosa','2016','126,000','3,000',7070,'1781244838909'],
    ['Toyota','Coaster','2005','167,000','4,000',20320,'1775202668269'],
    ['Nissan','Civilian','2012','34,000','4,500',15030,'1782980019105'],
    ['Nissan','Civilian','2002','242,000','4,200',6450,'1781688303253']
  ],
  trucks: [
    ['Hino','Dutro','2013','249,000','4,000',10080,'1783590391987'],
    ['Toyota','Dyna','2014','97,000','2,000',6960,'1791793861102'],
    ['Isuzu','ELF','2017','261,000','2,990',8070,'1789037876658'],
    ['Nissan','Atlas','1995','8,000','2,000',6820,'1774516226383'],
    ['Isuzu','ELF','2004','8,000','4,800',9630,'1793618611841'],
    ['Isuzu','ELF','2016','94,000','3,000',8390,'1784265130556'],
    ['Mitsubishi','Canter','1992','139,000','4,200',16600,'1794981591977'],
    ['Daihatsu','Hijet','2025','1,000','660',13760,'1774255269625'],
    ['Isuzu','ELF Truck','2006','123,000','4,770',16380,'1774335902677'],
    ['Mazda','Titan','2007','171,000','2,000',7100,'1787716170819']
  ],
  cars: [
    ['Suzuki','Swift','2015','62,000','1,242',5940,'1774257752871'],
    ['Toyota','Camry','2019','90,000','2,500',11160,'1787894237856'],
    ['Toyota','Camry','2019','111,000','2,500',9990,'1787891364772'],
    ['Toyota','Camroad','2000','151,000','3,000',12500,'1789637665514'],
    ['Toyota','Harrier','2018','33,000','1,980',14000,'1774517399760'],
    ['Honda','Vezel','2019','255,000','1,500',11000,'1774335565940'],
    ['Honda','Fit','2021','99,000','1,500',8070,'1787300585512'],
    ['Nissan','Note','2017','35,000','1,200',4420,'1795427693307'],
    ['Toyota','Aqua','2018','83,000','1,500',6470,'1795773943702'],
    ['Subaru','Stella','2010','124,000','660',1810,'1785911782983']
  ],
  bikes: [
    ['Honda','Rebel','2020','21,000','250',3990,'1785141190565'],
    ['Honda','GB350S','2023','11,000','348',4080,'1785235812979'],
    ['Yamaha','MT-03 ABS','2020','7,000','320',3520,'1785816815481'],
    ['Honda','GB350','2022','2,000','348',3920,'1785218976919'],
    ['Honda','Rebel 250','2020','9,000','250',3940,'1785137718757'],
    ['Harley-Davidson','X350','2024','69','350',4440,'1784871994406'],
    ['Honda','Rebel 250','2019','19,000','250',3810,'1785134028347'],
    ['Honda','Rebel 250','2019','7,121','250',3920,'1785135546556'],
    ['Honda','GB350S','2022','15,000','348',3660,'1785212235510'],
    ['Harley-Davidson','X350','2023','290','350',4500,'1784911905356']
  ],
  machinery: [
    ['Komatsu','SD25-6','2005','--','--',13490,'1777364934160'],
    ['Mikasa','MRH-700DSA','2024','--','--',12620,'1777957491219'],
    ['Yanmar','SV05','2013','--','--',9250,'1776923519690'],
    ['Komatsu','SG10C-5','2005','--','--',11620,'1777351301654'],
    ['Caterpillar','BD2J','2004','--','--',13990,'1777890369221'],
    ['Yanmar','V2-3B','2007','--','--',12420,'1777353840264'],
    ['Komatsu','JV25DW-3','2004','--','--',15310,'1777962034709'],
    ['Komatsu','GD705A-4AE','2003','--','--',39900,'1782108796829'],
    ['Komatsu','PC138US-8','2009','--','--',20200,'1777283615738'],
    ['Caterpillar','901B','2005','--','--',14820,'1777374481866']
  ],
  discounted: [
    ['Toyota','Yaris','2005','--','--',6620,'1776853630393','cars',7270],
    ['Toyota','Hiace Van','2005','--','--',6750,'1777539331643','cars',7380],
    ['Toyota','Yaris','2005','--','--',6410,'1776852870686','cars',7060],
    ['Hino','Liesse','2005','--','--',14860,'1777527098439','buses',15890],
    ['Toyota','Toyoace','2005','--','--',6810,'1777887271290','trucks',7810],
    ['Hino','Liesse','2005','--','--',13000,'1777459442991','buses',14000],
    ['Nissan','Civilian','2005','--','--',17130,'1777453910970','buses',18130],
    ['Mitsubishi','BD2J','2005','--','--',15510,'1777891404998','machinery',16510],
    ['Yanmar','C12R-B','2005','--','--',8620,'1777977238175','machinery',9250],
    ['Hitachi','ZC35C-3','2005','--','--',17410,'1777962793557','machinery',18040]
  ]
};

const COLOURS = ['White','White','Silver','Black','Pearl White','Grey','Blue','Red'];
let _n = 17680;
const STOCK = [];
for (const [group, rows] of Object.entries(RAW)) {
  rows.forEach((r, i) => {
    const cat = r[7] || group;
    const heavy = cat === 'trucks' || cat === 'buses' || cat === 'machinery';
    STOCK.push({
      id: String(_n--), group, cat,
      make: r[0], model: r[1], year: r[2], km: r[3], cc: r[4], price: r[5],
      img: VIMG + r[6] + '.png', was: r[8] || 0,
      name: r[0] + ' ' + r[1],
      title: r[0] + ' ' + r[1] + ' (' + r[2] + ')',
      fuel: cat === 'bikes' || cat === 'cars' ? 'Gasoline' : 'Diesel',
      trans: cat === 'cars' ? 'Automatic' : cat === 'machinery' ? '--' : 'Manual',
      drive: cat === 'bikes' || cat === 'machinery' ? '--' : (i % 4 === 3 ? '4WD' : '2WD'),
      colour: COLOURS[(i + _n) % COLOURS.length],
      chassis: 'ASK', steering: cat === 'bikes' || cat === 'machinery' ? '--' : 'RHD',
      seats: cat === 'buses' ? '29' : cat === 'cars' ? '5' : cat === 'bikes' ? '2' : '3',
      status: (i === 3 && group === 'buses') ? 'Reserved' : 'Available',
      location: 'Japan', views: (i * 7 + 3) % 40, isNew: group === 'latest' && i < 3
    });
  });
}

const CATEGORIES = [
  ['latest', 'Latest Vehicles'], ['buses', 'Latest Buses'], ['trucks', 'Latest Trucks'],
  ['cars', 'Latest Cars & Vans'], ['bikes', 'Latest Bikes'], ['machinery', 'Latest Machinery'],
  ['discounted', 'Discounted Vehicles']
];

// sprite crops on the current site's spriteMid.png: [label, x, y, w, h]
const BRANDS = [
  ['Toyota',2,2,45,29],['Nissan',53,2,35,30],['Honda',94,2,32,30],['Mazda',134,2,34,30],['Suzuki',176,2,25,30],
  ['Daihatsu',209,2,44,30],['Subaru',260,2,52,30],['Mitsubishi',319,2,31,30],['Mercedes',357,2,26,30],['BMW',389,2,28,30]
];
const BODY_TYPES = [
  ['Sedan Car',0,38,68,31],['SUV',74,38,60,31],['Wagon',142,38,71,31],['Coupe',221,38,72,31],['Hatchback',300,38,60,31],
  ['Sports Car',368,38,100,31],['Bus',4,71,64,31],['Pick Up',84,71,74,31],['Trucks',165,69,90,33],['Van',261,68,55,30]
];
const AUCTION_LOGOS = [[3,220],[89,220],[176,220],[263,220],[350,220],[2,260],[89,260],[176,260],[264,260],[2,300],[88,300]];

const NEWS = [
  ['1794194351250','Popular Japanese Cars for Export Buyer Guide','09 Nov, 2026','Japan is one of the world\'s leading sources of quality used vehicles for international markets. Japanese vehicles are widely recognised for their reliability, practical engineering, fuel efficiency and long-term value.'],
  ['1793585678918','How to Import Vehicles from Japan: A Complete Guide for Buyers Worldwide','02 Nov, 2026','Importing a vehicle from Japan is a popular choice for buyers around the world. Japan offers a wide selection of used passenger cars, SUVs, trucks, buses, motorcycles and construction machinery at competitive prices.'],
  ['1792986060446','Tips for Buying Buses from Japan Dealer Stock: A Complete Buyer’s Guide','26 Oct, 2026','What to check before you buy a used bus from Japan dealer stock, from seating and engine condition to documents and shipping.'],
  ['1792381734825','Top 5 Japanese Trucks for Construction Sites: A Complete Guide for Overseas Buyers','19 Oct, 2026','The Japanese trucks overseas buyers choose most for construction work, and what makes each one a good fit.'],
  ['1791169476348','Largest Car Auction Houses in Japan: 2026 Buyer Guide','05 Oct, 2026','A look at Japan’s biggest auction houses, including USS, TAA, JU and ARAI, and how overseas buyers can access them.'],
  ['1790561992878','5 Important Checks Before Buying a Used Vehicle from Japan','28 Sep, 2026','Five checks to make before you pay for a used vehicle from Japan, from the auction grade to the export documents.']
];

const TESTIMONIALS = [
  ['1794972131220','Ms. Samantha McKenzie','Bahamas','Best car exporter in Japan. Highly trusted!','The car is far better than I expected. The pictures didn’t do it justice. I thought I would have to do a deep clean, but to my surprise the car looks almost brand new, and everything is working perfectly. Thank you to the Chikara team for helping me select a car that suits my lifestyle.'],
  ['1794363976520','Valued customer','DR Congo','The bus arrived on time and in perfect condition!','I am writing to confirm that I have received my Mitsubishi Fuso Rosa in excellent condition, just like in the pictures. Thank you very much.'],
  ['1793934113689','Valued customer','United Arab Emirates','Chikara LLC has excellent service and support','I purchased a Honda CRF1000L Africa Twin from Chikara LLC. The bike is in excellent condition, best price on the market. The team helped me with the documents and arranged transportation to Abu Dhabi.'],
  ['1793156356125','Valued customer','Tanzania','A great experience and a big step for my business!','I’m really happy with my Mitsubishi Fuso Canter. I received it in good condition at the port of Dar es Salaam and drove it over 1,300 km to Kigoma without any problems.'],
  ['1792552910156','Valued customer','Kenya','Great value for the price','I received my 2019 Toyota Hilux in perfect condition. The vehicle is mechanically good and works well. My family and I quite like the vehicle.']
];

const TEAM = [
  ['James Carter','Sales Executive','+81-70-1523-4427','JamesCarter.png'],
  ['Kevin Ralston','Sales Executive','+81-70-1487-5862','kevin-new.png'],
  ['Sarah Dawn','Sales Executive','+81-70-6481-6439','sarah.png']
];

const GALLERY = [10,1,11,8,12,2,6,7,4,13,5,3];

const COUNTRIES = ['Australia','Bahamas','Bangladesh','Barbados','DR Congo','Fiji','Ghana','Guyana','Ireland','Jamaica','Kenya','Malawi','Mongolia','Mozambique','New Zealand','Pakistan','Sri Lanka','Tanzania','Trinidad and Tobago','Uganda','United Arab Emirates','United Kingdom','Zambia','Zimbabwe'];

const BANNERS = [
  ['banner-4','Chikara LLC Auction Banner','auction.html'],
  ['banner-1','Chikara LLC Stock Banner','stock.html'],
  ['banner-6','Chikara LLC Stock Banner','stock.html'],
  ['banner-5','Chikara LLC Machinery Banner','stock.html?cat=machinery'],
  ['banner-7','Chikara LLC Inspection Banner','about.html'],
  ['banner-3','Chikara LLC Testimonial Banner','testimonials.html'],
  ['banner-2','Chikara LLC Shipping Banner','how-to-buy.html']
];
