
package controllers

import javax.inject._
import play.api.mvc._
import play.api.libs.json._
import models.BudgetState
import play.api.libs.cors.CORSActionBuilder

@Singleton
class HomeController @Inject()(val controllerComponents: ControllerComponents, cors: CORSActionBuilder) 
  extends BaseController {

  private var budgetState = BudgetState(
    income = 0.0,
    balance = 0.0,
    startDate = java.time.LocalDate.now.toString,
    endDate = java.time.LocalDate.now.plusDays(14).toString,
    bills = Map(
      "Citi - Costco" -> 0.0,
      "Discover - Sornali" -> 0.0,
      "Amazon - Chase" -> 0.0,
      "Apple - Goldman Sachs" -> 0.0,
      "Nordstrom" -> 0.0,
      "Amex - Delta" -> 0.0,
      "Amex - Ammu" -> 0.0,
      "Discover - Ammu" -> 0.0,
      "Citi - Sornali" -> 0.0,
      "US-Bank" -> 0.0,
      "Apartment APS Bill" -> 0.0,
      "Savings" -> 0.0,
      "Verizon" -> 0.0,
      "Xfinity" -> 0.0,
      "Care Credit" -> 0.0,
      "Inspired Dentistry" -> 0.0,
      "Cox" -> 0.0,
      "Subaru" -> 0.0,
      "Insurance" -> 0.0,
      "Rent" -> 0.0,
      "Shannon Sessions" -> 0.0,
      "Dr Sur Sessions" -> 0.0,
      "Dr Malak Sessions" -> 0.0,
      "Tesla (lease + FSD)" -> 0.0
    )
  )

  def getBudget() = cors.Action {
    Ok(Json.toJson(budgetState))
  }

  def updateBudget() = cors.Action(parse.json) { request =>
    request.body.validate[BudgetState].map { newState =>
      budgetState = newState
      Ok(Json.toJson(budgetState))
    }.getOrElse(BadRequest("Invalid data"))
  }
}
