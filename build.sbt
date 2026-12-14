name := "budget-tracker"
version := "1.0"
scalaVersion := "2.13.8"

lazy val root = (project in file("."))
  .enablePlugins(PlayScala)
  .settings(
    libraryDependencies ++= Seq(
      guice,
      "com.typesafe.play" %% "play-slick" % "5.4.0",
      "com.typesafe.play" %% "play-json" % "2.10.8",
      "org.scalatestplus.play" %% "scalatestplus-play" % "5.1.0" % Test,
      "com.h2database" % "h2" % "1.4.200"
    )
  )

// Add resolver for Play Framework
resolvers += "Akka Snapshot Repository" at "https://repo.akka.io/snapshots/"
resolvers += "Typesafe repository" at "https://repo.typesafe.com/typesafe/releases/"

// Play framework settings
PlayKeys.playDefaultPort := 9000