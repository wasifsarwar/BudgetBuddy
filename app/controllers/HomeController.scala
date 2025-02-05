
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
      "Discover - somail" -> 0.0,
      "Amazon - Chase" -> 0.0,
      "Apple - Jennifer" -> 0.0,
      "Nordstrom" -> 0.0,
      "Amex - Delta" -> 0.0,
      "Amex-Home" -> 0.0,
      "Discover - Home" -> 0.0,
      "Citi" -> 0.0,
      "US BANK" -> 0.0,
      "APT BILLS" -> 0.0,
      "SAVINGS" -> 0.0,
      "Aflmly 122" -> 0.0,
      "Care Credit" -> 0.0,
      "Inspired Dentistry" -> 0.0,
      "Cox" -> 0.0,
      "Summit / Geico" -> 0.0,
      "RENT" -> 0.0,
      "Malik Cost" -> 0.0,
      "Verizon" -> 0.0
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
