package main

import (
	"os"
	"path/filepath"
	"strings"
	"testing"

	"github.com/gemaraproj/go-gemara"
	"github.com/privateerproj/privateer-sdk/config"
)

func TestCheckLicense(t *testing.T) {
	cases := []struct {
		name    string
		payload fixturePayload
		want    gemara.Result
	}{
		{"present", fixturePayload{listed: true, found: true, contents: []byte("Apache-2.0\n")}, gemara.Passed},
		{"missing", fixturePayload{listed: true}, gemara.Failed},
		{"empty", fixturePayload{listed: true, found: true, contents: []byte("  \n")}, gemara.Failed},
		{"unreadable directory", fixturePayload{root: "unavailable", listErr: os.ErrPermission}, gemara.NeedsReview},
		{"unreadable file", fixturePayload{listed: true, found: true, readErr: os.ErrPermission}, gemara.NeedsReview},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			got, message, _ := checkLicense(tc.payload)
			if got != tc.want || message == "" {
				t.Fatalf("checkLicense() = %v, %q; want %v and a diagnostic", got, message, tc.want)
			}
		})
	}
}

func TestLoadFixture(t *testing.T) {
	root := t.TempDir()
	if err := os.WriteFile(filepath.Join(root, "LICENSE"), []byte("training fixture\n"), 0o600); err != nil {
		t.Fatal(err)
	}
	payload, err := loadFixture(&config.Config{Vars: map[string]interface{}{"fixture_root": root}})
	if err != nil {
		t.Fatal(err)
	}
	got, ok := payload.(fixturePayload)
	if !ok || !got.listed || !got.found || string(got.contents) != "training fixture\n" {
		t.Fatalf("unexpected fixture payload: %#v", payload)
	}
}

func TestLoadFixtureUncertainty(t *testing.T) {
	cases := []struct {
		name       string
		directory  bool
		want       gemara.Result
		confidence gemara.ConfidenceLevel
		prefix     string
	}{
		{"missing", false, gemara.Failed, gemara.High, "directory listing contains no LICENSE file"},
		{"directory", true, gemara.NeedsReview, gemara.Low, "LICENSE was listed but could not be read:"},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			root := t.TempDir()
			if tc.directory {
				if err := os.Mkdir(filepath.Join(root, "LICENSE"), 0o700); err != nil {
					t.Fatal(err)
				}
			}
			loaded, err := loadFixture(&config.Config{Vars: map[string]interface{}{"fixture_root": root}})
			if err != nil {
				t.Fatal(err)
			}
			payload, ok := loaded.(fixturePayload)
			if !ok || !payload.listed || payload.found != tc.directory {
				t.Fatalf("unexpected observation: %#v", loaded)
			}
			if tc.directory && payload.readErr == nil {
				t.Fatal("reading a directory as LICENSE must preserve the read error")
			}
			result, message, confidence := checkLicense(payload)
			if result != tc.want || confidence != tc.confidence || !strings.HasPrefix(message, tc.prefix) {
				t.Fatalf("got %v, %q, %v; want %v, prefix %q, %v", result, message, confidence, tc.want, tc.prefix, tc.confidence)
			}
		})
	}
}
