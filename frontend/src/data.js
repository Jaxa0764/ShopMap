export const categories = [
  { id: 'all', name: 'Barchasi', icon: '✨' }, { id: 'grocery', name: 'Oziq-ovqat', icon: '🥑' },
  { id: 'clothes', name: 'Kiyim-kechak', icon: '👕' }, { id: 'electronics', name: 'Elektronika', icon: '🎧' },
  { id: 'home', name: 'Uy-ro‘zg‘or', icon: '🪴' }, { id: 'beauty', name: 'Go‘zallik', icon: '🧴' },
  { id: 'pharmacy', name: 'Dorixona', icon: '💊' }
];
export const stores = [
 {id:'s1',name:'Korzinka — Mustaqillik',category:'grocery',categoryName:'Supermarket',address:'Mustaqillik ko‘chasi, 12',distance:'0.4 km',rating:4.8,open:true,lat:40.3864,lng:71.7864,accent:'#e8f7ef',emoji:'🛒',cover:'https://images.unsplash.com/photo-1542838132-92c53300491e?w=900&q=85',products:34},
 {id:'s2',name:'Baraka Market',category:'grocery',categoryName:'Oziq-ovqat',address:'Al-Farg‘oniy ko‘chasi, 45',distance:'0.8 km',rating:4.6,open:true,lat:40.3912,lng:71.7818,accent:'#fff2df',emoji:'🥬',cover:'https://images.unsplash.com/photo-1542838132-92c53300491e?w=900&q=85',products:28},
 {id:'s3',name:'Techno House',category:'electronics',categoryName:'Elektronika',address:'Navbahor ko‘chasi, 8',distance:'1.1 km',rating:4.9,open:true,lat:40.3808,lng:71.7928,accent:'#e9efff',emoji:'🎧',cover:'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=900&q=85',products:19},
 {id:'s4',name:'Urban Style',category:'clothes',categoryName:'Kiyim-kechak',address:'Sohibqiron Temur ko‘chasi, 21',distance:'1.3 km',rating:4.7,open:false,lat:40.3952,lng:71.7902,accent:'#fceaf0',emoji:'👟',cover:'https://images.unsplash.com/photo-1445205170230-053b83016050?w=900&q=85',products:42},
 {id:'s5',name:'Ziyo Dorixona',category:'pharmacy',categoryName:'Dorixona',address:'Alisher Navoiy ko‘chasi, 6',distance:'1.5 km',rating:4.5,open:true,lat:40.3778,lng:71.7805,accent:'#e6f5fa',emoji:'💊',cover:'https://images.unsplash.com/photo-1576602976047-174e57a47881?w=900&q=85',products:56},
 {id:'s6',name:'Home & Decor',category:'home',categoryName:'Uy-ro‘zg‘or',address:'Yangi bozor, 3-qator',distance:'1.8 km',rating:4.6,open:true,lat:40.3890,lng:71.8004,accent:'#f1eee7',emoji:'🪴',cover:'https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=900&q=85',products:23}
];
export const products = [
 {id:'p1',name:'Sut 1 litr',brand:'Musaffo',price:12000,oldPrice:14000,unit:'1 dona',storeId:'s1',category:'grocery',emoji:'🥛',image:'https://images.unsplash.com/photo-1563636619-e9143da7973b?w=500&q=80',stock:true},
 {id:'p2',name:'Tuxum',brand:'Fermadan',price:18000,unit:'10 dona',storeId:'s1',category:'grocery',emoji:'🥚',image:'https://images.unsplash.com/photo-1506976785307-8732e854ad03?w=500&q=80',stock:true},
 {id:'p3',name:'Non',brand:'Tandir non',price:4000,unit:'1 dona',storeId:'s2',category:'grocery',emoji:'🍞',image:'https://images.unsplash.com/photo-1509440159596-0249088772ff?w=500&q=80',stock:true},
 {id:'p4',name:'Olma',brand:'Mahalliy',price:16000,unit:'1 kg',storeId:'s2',category:'grocery',emoji:'🍎',image:'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=500&q=80',stock:true},
 {id:'p5',name:'Simsiz quloqchin',brand:'SoundPro',price:289000,unit:'1 dona',storeId:'s3',category:'electronics',emoji:'🎧',image:'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&q=80',stock:true},
 {id:'p6',name:'Sport krossovka',brand:'Urban',price:349000,unit:'1 juft',storeId:'s4',category:'clothes',emoji:'👟',image:'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&q=80',stock:true},
 {id:'p7',name:'Vitamin C',brand:'Health+',price:32000,unit:'1 qadoq',storeId:'s5',category:'pharmacy',emoji:'💊',image:'https://images.unsplash.com/photo-1550572017-edd951b55104?w=500&q=80',stock:true},
 {id:'p8',name:'Aromatik sham',brand:'HomeMood',price:45000,unit:'1 dona',storeId:'s6',category:'home',emoji:'🕯️',image:'https://images.unsplash.com/photo-1603006905003-be475563bc59?w=500&q=80',stock:true}
];
export const money = n => new Intl.NumberFormat('uz-UZ').format(n) + ' so‘m';
