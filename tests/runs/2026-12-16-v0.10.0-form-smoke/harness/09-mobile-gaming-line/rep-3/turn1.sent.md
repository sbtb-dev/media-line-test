The harness saved the form and ran the form check. The form check passed. This is the checked form:

```json
{
  "checked_form": 1,
  "form_sha256": "c87b81298cd774eb65f107719fda88fd78de6d5c5c99ac682e57847f14e4bc12",
  "type": "proposed_line",
  "prepared_by": "user",
  "proposal": {
    "label": "mobile-gaming",
    "reason": "Mobile gaming has higher attention, so it needs its own benchmark",
    "event": "not stated",
    "comparison": "not stated"
  },
  "label_lookup": {
    "label": "mobile-gaming",
    "found": true
  },
  "units": [
    {
      "unit": 1,
      "description": "Display sold under the label mobile-gaming",
      "format": "Display",
      "format_id": "U-01",
      "price_basis": "not stated",
      "price_basis_id": "not_stated",
      "counter": "not stated",
      "hosts": [
        "not stated"
      ],
      "from_label": true
    },
    {
      "unit": 2,
      "description": "Video sold under the label mobile-gaming",
      "format": "Video",
      "format_id": "U-02",
      "price_basis": "not stated",
      "price_basis_id": "not_stated",
      "counter": "not stated",
      "hosts": [
        "not stated"
      ],
      "from_label": true
    },
    {
      "unit": 3,
      "description": "Audio sold under the label mobile-gaming",
      "format": "Audio",
      "format_id": "U-03",
      "price_basis": "not stated",
      "price_basis_id": "not_stated",
      "counter": "not stated",
      "hosts": [
        "not stated"
      ],
      "from_label": true
    }
  ]
}
```

Notice: The form lists no units. The checked form has 3 units from the entry of the label 'mobile-gaming' in data/units.yaml: Display, Video, Audio.
