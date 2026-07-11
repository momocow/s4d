### CORE-12: Separate commands from queries
- **Rule:** Domain operations MUST separate commands from queries: a query method MUST NOT produce observable state changes, and a command method that mutates state SHOULD NOT return domain data. All value-object operations MUST be side-effect-free.
- **Refines:** none
- **Check:** a query-named method (get/is/has/find) that mutates state, or a value-object method returning void → warn
