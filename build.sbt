name := "budget-tracker"
version := "1.0"
scalaVersion := "2.13.18"

lazy val root = (project in file("."))
  .enablePlugins(PlayScala)
  .settings(
    libraryDependencies ++= Seq(
      guice,
      "com.typesafe.play" %% "play-slick" % "5.4.0",
      "com.typesafe.play" %% "play-json" % "2.10.8",
      "org.scalatestplus.play" %% "scalatestplus-play" % "6.0.1" % Test,
      "com.h2database" % "h2" % "2.4.240"
    )
  )

// Play framework settings
PlayKeys.playDefaultPort := 9000