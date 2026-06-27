package ru.practicum.pageobjects;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class OrderSuccessPage {

    private final WebDriver driver;

    private final By successModal = By.xpath(".//div[contains(text(), 'Заказ оформлен')]");

    public OrderSuccessPage(WebDriver driver) {
        this.driver = driver;
    }

    public boolean isOrderCreated() {
        return driver.findElement(successModal).isDisplayed();
    }
}