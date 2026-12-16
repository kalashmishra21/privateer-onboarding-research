package main

import (
	"fmt"
	"os"
	"path/filepath"
	"strings"

	"github.com/gemaraproj/go-gemara"
	"github.com/privateerproj/privateer-sdk/config"
)

type fixturePayload struct {
	root     string
	listed   bool
	listErr  error
	found    bool
	contents []byte
	readErr  error
}

// loadFixture reads only the requested local directory and LICENSE file.
func loadFixture(cfg *config.Config) (any, error) {
	root := cfg.GetString("fixture_root")
	payload := fixturePayload{root: root}
	if root == "" {
		return payload, fmt.Errorf("fixture_root must be a nonempty string")
	}
	entries, err := os.ReadDir(root)
	if err != nil {
		payload.listErr = err
		return payload, nil
	}
	payload.listed = true
	for _, entry := range entries {
		if entry.Name() == "LICENSE" {
			payload.found = true
			break
		}
	}
	if payload.found {
		payload.contents, payload.readErr = os.ReadFile(filepath.Join(root, "LICENSE"))
	}
	return payload, nil
}

// checkLicense demonstrates positive observation and explicit uncertainty.
// It does not judge license validity or legal compliance.
func checkLicense(p fixturePayload) (gemara.Result, string, gemara.ConfidenceLevel) {
	if !p.listed {
		return gemara.NeedsReview, fmt.Sprintf("could not list fixture directory %q: %v", p.root, p.listErr), gemara.Low
	}
	if !p.found {
		return gemara.Failed, "directory listing contains no LICENSE file", gemara.High
	}
	if p.readErr != nil {
		return gemara.NeedsReview, fmt.Sprintf("LICENSE was listed but could not be read: %v", p.readErr), gemara.Low
	}
	if strings.TrimSpace(string(p.contents)) == "" {
		return gemara.Failed, "LICENSE exists but contains no non-whitespace text", gemara.High
	}
	return gemara.Passed, "LICENSE exists and contains non-whitespace text; license validity was not assessed", gemara.High
}
