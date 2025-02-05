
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
    bills = Map(
      "Rent/Mortgage" -> 0.0,
      "Utilities" -> 0.0,
      "Groceries" -> 0.0,
      "Transportation" -> 0.0,
      "Insurance" -> 0.0,
      "Phone/Internet" -> 0.0,
      "Entertainment" -> 0.0,
      "Healthcare" -> 0.0,
      "Savings" -> 0.0,
      "Miscellaneous" -> 0.0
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
