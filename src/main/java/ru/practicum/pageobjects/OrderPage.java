package ru.practicum.pageobjects;

import org.openqa.selenium.By;
import org.openqa.selenium.Keys;
import org.openqa.selenium.WebDriver;

public class OrderPage {

    private final WebDriver driver;

    private final By nameInput = By.xpath(".//input[@placeholder='* Имя']");
    private final By surnameInput = By.xpath(".//input[@placeholder='* Фамилия']");
    private final By addressInput = By.xpath(".//input[@placeholder='* Адрес: куда привезти заказ']");
    private final By metroInput = By.xpath(".//input[@placeholder='* Станция метро']");
    private final By phoneInput = By.xpath(".//input[@placeholder='* Телефон: на него позвонит курьер']");
    private final By nextButton = By.xpath(".//button[text()='Далее']");

    private final By dateInput = By.xpath(".//input[@placeholder='* Когда привезти самокат']");
    private final By rentalPeriodDropdown = By.className("Dropdown-placeholder");
    private final By commentInput = By.xpath(".//input[@placeholder='Комментарий для курьера']");
    private final By orderButton = By.xpath(".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']");
    private final By confirmOrderButton = By.xpath(".//button[text()='Да']");

    public OrderPage(WebDriver driver) {
        this.driver = driver;
    }

    public void fillFirstOrderPage(String name, String surname, String address, String metro, String phone) {
        driver.findElement(nameInput).sendKeys(name);
        driver.findElement(surnameInput).sendKeys(surname);
        driver.findElement(addressInput).sendKeys(address);
        driver.findElement(metroInput).sendKeys(metro);
        driver.findElement(By.xpath(".//div[text()='" + metro + "']")).click();
        driver.findElement(phoneInput).sendKeys(phone);
        driver.findElement(nextButton).click();
    }

    public void fillSecondOrderPage(String date, String rentalPeriod, String colour, String comment) {
        driver.findElement(dateInput).sendKeys(date);
        driver.findElement(dateInput).sendKeys(Keys.ENTER);

        driver.findElement(rentalPeriodDropdown).click();
        driver.findElement(By.xpath(".//div[text()='" + rentalPeriod + "']")).click();

        driver.findElement(By.xpath(".//label[text()='" + colour + "']")).click();

        driver.findElement(commentInput).sendKeys(comment);
        driver.findElement(orderButton).click();
        driver.findElement(confirmOrderButton).click();
    }
}