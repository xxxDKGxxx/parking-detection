import {prop, parkingCoordinates} from "./constants.js"
import {readData} from "./readData.js"


document.addEventListener('DOMContentLoaded', async () => {
   
    const url = '../data/is_free.json';
    const parkingData = await readData(url); // wczytuje dane o parkingach

    const parkingLot = document.querySelector('.parking-lot'); // pobieram kontener ze zdjeciem parkingu
    parkingLot.style.width = 65 * prop + 'vh'; // ustawiam szerokosc proporcjonalnie do wysokosci, by nie zmieniac proporcji parkingu

    const freeSpacesCounter = document.getElementById('free-spaces');       // pobieram kontenery zawierajace informacje o ilosci wolnych miejsc...
    const largeDisplay = document.getElementById('large-display');          // ich wiekszym pokazie oraz przyciski do pokazania mapy parkingu...
    const showMapButton = document.getElementById('show-map');              // i liczby miejsc
    const showFreeCountButton = document.getElementById('show-free-count');                                                                          

    let freeSpacesCount = 0;

    parkingData.forEach((isFree, index) => {
        if (isFree) freeSpacesCount++; // przy kazdej iteracji sprawdzam, czy parking jest wolny. Jesli tak, inkrementuje liczbe miejsc

        const space = document.createElement('div');
        space.className = `parking-space ${isFree ? 'free' : 'occupied'}`; // tworze pole opisujace stan parkingu
        space.style.top = parkingCoordinates[index].top; 
        space.style.left = parkingCoordinates[index].left; // dostosowuje wspolrzedne na podstawie utworzonych danych
        parkingLot.appendChild(space); // dodaje kontener
    });

    freeSpacesCounter.textContent = freeSpacesCount; // zwracam do kontenera liczbe wolnych miejsc

    showMapButton.addEventListener('click', () => { // opis, jak ma sie zachowywac strona przy kliknieciu przycisku showMapButton
        largeDisplay.style.display = 'none';
        parkingLot.style.display = 'block';                         // wyswietlony zostaje tylko parking
        document.getElementById('counter').style.display = 'block'; // oraz podtytul z liczba wolnych miejsc
    });

    showFreeCountButton.addEventListener('click', () => { // opis, jak ma sie zachowywac strona przy kliknieciu przycisku showFreeCountButton
        largeDisplay.textContent = freeSpacesCount;
        largeDisplay.style.display = 'block'; // wyswietlona zostaje tylko liczba wolnych miejsc
        parkingLot.style.display = 'none';
        document.getElementById('counter').style.display = 'none';
    });
});