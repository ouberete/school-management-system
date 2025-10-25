import { Component, OnInit, ViewChild } from '@angular/core';
import { MatTableDataSource } from '@angular/material/table';
import { MatPaginator } from '@angular/material/paginator';
import { MatSort } from '@angular/material/sort';
import { SelectionModel } from '@angular/cdk/collections';

export interface MyClass {
  id: number;
  className: string;
  subject: string;
  time: string;
  roomNo: string;
}

const MY_CLASSES_DATA: MyClass[] = [
  {
    id: 1,
    className: 'Class 1A',
    subject: 'Mathematics',
    time: '9:00 AM - 10:00 AM',
    roomNo: '101',
  },
  {
    id: 2,
    className: 'Class 2B',
    subject: 'Physics',
    time: '10:00 AM - 11:00 AM',
    roomNo: '102',
  },
  {
    id: 3,
    className: 'Class 3C',
    subject: 'Chemistry',
    time: '11:00 AM - 12:00 PM',
    roomNo: '103',
  },
  {
    id: 4,
    className: 'Class 4D',
    subject: 'Biology',
    time: '1:00 PM - 2:00 PM',
    roomNo: '104',
  },
  {
    id: 5,
    className: 'Class 5E',
    subject: 'Computer Science',
    time: '2:00 PM - 3:00 PM',
    roomNo: '105',
  },
];

import { MatCheckboxModule } from '@angular/material/checkbox';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatMenuModule } from '@angular/material/menu';
import { MatSortModule } from '@angular/material/sort';
import { MatTableModule } from '@angular/material/table';
import { MatPaginatorModule } from '@angular/material/paginator';
import { MatTooltipModule } from '@angular/material/tooltip';
import { BreadcrumbComponent } from '@shared/components/breadcrumb/breadcrumb.component';
import { NgClass } from '@angular/common';
import { FeatherIconsComponent } from '@shared/components/feather-icons/feather-icons.component';

@Component({
  selector: 'app-my-classes',
  templateUrl: './my-classes.component.html',
  styleUrls: ['./my-classes.component.scss'],
  standalone: true,
  imports: [
    BreadcrumbComponent,
    MatTableModule,
    MatPaginatorModule,
    MatSortModule,
    MatCheckboxModule,
    MatButtonModule,
    MatIconModule,
    MatMenuModule,
    MatTooltipModule,
    NgClass,
    FeatherIconsComponent,
  ],
})
export class MyClassesComponent implements OnInit {
  displayedColumns: string[] = [
    'select',
    'className',
    'subject',
    'time',
    'roomNo',
    'actions',
  ];
  dataSource = new MatTableDataSource<MyClass>(MY_CLASSES_DATA);
  selection = new SelectionModel<MyClass>(true, []);

  @ViewChild(MatPaginator) paginator!: MatPaginator;
  @ViewChild(MatSort) sort!: MatSort;

  ngOnInit() {
    this.dataSource.paginator = this.paginator;
    this.dataSource.sort = this.sort;
  }

  applyFilter(event: Event) {
    const filterValue = (event.target as HTMLInputElement).value;
    this.dataSource.filter = filterValue.trim().toLowerCase();

    if (this.dataSource.paginator) {
      this.dataSource.paginator.firstPage();
    }
  }

  /** Whether the number of selected elements matches the total number of rows. */
  isAllSelected() {
    const numSelected = this.selection.selected.length;
    const numRows = this.dataSource.data.length;
    return numSelected === numRows;
  }

  /** Selects all rows if they are not all selected; otherwise clear selection. */
  masterToggle() {
    this.isAllSelected()
      ? this.selection.clear()
      : this.dataSource.data.forEach((row) => this.selection.select(row));
  }

  /** The label for the checkbox on the passed row */
  checkboxLabel(row?: MyClass): string {
    if (!row) {
      return `${this.isAllSelected() ? 'select' : 'deselect'} all`;
    }
    return `${this.selection.isSelected(row) ? 'deselect' : 'select'} row ${
      row.id + 1
    }`;
  }

  refresh() {
    // Implement refresh logic here, e.g., refetch data
  }

  exportExcel() {
    // Implement export to Excel logic here
  }
}
