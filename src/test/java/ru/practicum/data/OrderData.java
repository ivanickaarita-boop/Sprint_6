package ru.practicum.data;

public class OrderData {

    public String name;
    public String surname;
    public String address;
    public String metro;
    public String phone;
    public String date;
    public String rentalPeriod;
    public String colour;
    public String comment;

    public OrderData(String name, String surname, String address, String metro, String phone,
                     String date, String rentalPeriod, String colour, String comment) {
        this.name = name;
        this.surname = surname;
        this.address = address;
        this.metro = metro;
        this.phone = phone;
        this.date = date;
        this.rentalPeriod = rentalPeriod;
        this.colour = colour;
        this.comment = comment;
    }
}