package main

import (
	"embed"
	"fmt"
	"os"

	"github.com/privateerproj/privateer-sdk/command"
	"github.com/privateerproj/privateer-sdk/pluginkit"
)

const (
	pluginName    = "fixture-license"
	pluginVersion = "0.1.0-research"
	catalogID     = "EDU.Fixture"
	requirementID = "EDU.Fixture.C01.AR01"
)

//go:embed catalogs
var catalogs embed.FS

func main() {
	orchestrator := &pluginkit.EvaluationOrchestrator{
		PluginName:    pluginName,
		PluginVersion: pluginVersion,
		PluginUri:     "github.com/kalashmishra21/privateer-onboarding-research",
	}
	orchestrator.AddLoader(loadFixture)
	orchestrator.AddRequiredVars([]string{"fixture_root"})
	if err := orchestrator.AddReferenceCatalogs("catalogs", catalogs); err != nil {
		fmt.Fprintln(os.Stderr, "load educational catalog:", err)
		os.Exit(1)
	}
	steps := map[string][]pluginkit.TypedAssessmentStep[fixturePayload]{
		requirementID: {checkLicense},
	}
	if err := pluginkit.AddEvaluationSuiteTyped[pluginkit.TypedAssessmentStep[fixturePayload], fixturePayload](orchestrator, catalogID, nil, steps); err != nil {
		fmt.Fprintln(os.Stderr, "register educational assessment:", err)
		os.Exit(1)
	}
	cmd := command.NewPluginCommands(pluginName, pluginVersion, "", "", orchestrator)
	if err := cmd.Execute(); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
