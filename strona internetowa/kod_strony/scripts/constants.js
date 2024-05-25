const w0 = 3.6;
const w = 8;
const m = 2.5;
const prop = 2057 / 3036;

const parkingCoordinates = [
    { top: '3.5%', left: w0 + '%' }, { top: '3.5%', left: (w0 + w + m) + '%' },
    { top: '3.5%', left: (w0 + 2 * w + 2 * m) + '%' }, { top: '3.5%', left: (w0 + 3 * w + 3 * m) + '%' },
    { top: '3.5%', left: (w0 + 4 * w + 4 * m) + '%' }, { top: '3.5%', left: (w0 + 5 * w + 5 * m) + '%' },
    { top: '3.5%', left: (w0 + 6 * w + 6 * m) + '%' }, { top: '3.5%', left: (w0 + 7 * w + 7 * m) + '%' },
    { top: '3.5%', left: (w0 + 8 * w + 8 * m) + '%' },
    { top: '27.5%', left: w0 + '%' }, { top: '27.5%', left: (w0 + w + m) + '%' },
    { top: '27.5%', left: (w0 + 2 * w + 2 * m) + '%' }, { top: '27.5%', left: (w0 + 3 * w + 3 * m) + '%' },
    { top: '27.5%', left: (w0 + 4 * w + 4 * m) + '%' }, { top: '27.5%', left: (w0 + 5 * w + 5 * m) + '%' },
    { top: '27.5%', left: (w0 + 6 * w + 6 * m) + '%' }, { top: '27.5%', left: (w0 + 7 * w + 7 * m) + '%' },
    { top: '39%', left: w0 + '%' }, { top: '39%', left: (w0 + w + m) + '%' },
    { top: '39%', left: (w0 + 2 * w + 2 * m) + '%' }, { top: '39%', left: (w0 + 3 * w + 3 * m) + '%' },
    { top: '39%', left: (w0 + 4 * w + 4 * m) + '%' }, { top: '39%', left: (w0 + 5 * w + 5 * m) + '%' },
    { top: '39%', left: (w0 + 6 * w + 6 * m) + '%' }, { top: '39%', left: (w0 + 7 * w + 7 * m) + '%' },
    { top: '62%', left: w0 + '%' }, { top: '62%', left: (w0 + w + m) + '%' },
    { top: '62%', left: (w0 + 2 * w + 2 * m) + '%' }, { top: '62%', left: (w0 + 3 * w + 3 * m) + '%' },
    { top: '62%', left: (w0 + 4 * w + 4 * m) + '%' }, { top: '62%', left: (w0 + 5 * w + 5 * m) + '%' },
    { top: '62%', left: (w0 + 6 * w + 6 * m) + '%' }, { top: '62%', left: (w0 + 7 * w + 7 * m) + '%' },
    { top: '73.5%', left: w0 + '%' }, { top: '73.5%', left: (w0 + w + m) + '%' },
    { top: '73.5%', left: (w0 + 2 * w + 2 * m) + '%' }, { top: '73.5%', left: (w0 + 3 * w + 3 * m) + '%' },
    { top: '73.5%', left: (w0 + 4 * w + 4 * m) + '%' }, { top: '73.5%', left: (w0 + 5 * w + 5 * m) + '%' },
    { top: '73.5%', left: (w0 + 6 * w + 6 * m) + '%' }, { top: '73.5%', left: (w0 + 7 * w + 7 * m) + '%' },
];

export {prop, parkingCoordinates}; // zmienne potrzebne do zachowania proporcji oraz wspolrzednych odpowiednich parkingow